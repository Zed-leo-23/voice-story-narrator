"""3편 긴 영상 V2: 대사 단위 컷(약 70컷, 5~12초)에 컷마다 시작→중간→임팩트→반응으로 이어지는 동작.
장면 루프를 쓰지 않고, 배경(captain.px.js 의 bg_*) 위에 인물 스프라이트를 컷 진행도(0~1)에 따라 직접 배치한다.
카메라 고정 (줌·팬·흔들림·플래시 없음), 휘프 없음, 배경음악 덕킹, 피크 -1.5dB 아래.

    python3 animation/marvel/long_03_v2.py            # 렌더
    python3 animation/marvel/long_03_v2.py --list     # 컷 목록만
    python3 animation/marvel/long_03_v2.py --frames 12.5 300   # 확인용 프레임
"""
import json, math, os, subprocess, sys, tempfile, wave
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "scripts")); sys.path.insert(0, HERE)
import make_short
from make_short import sentences
_argv = sys.argv; sys.argv = [sys.argv[0]]
import action_03 as A                      # 만화 효과음
sys.argv = _argv

REC = os.path.join(ROOT, "recordings", "marvel-03")
OUT = os.path.join(REC, {"22": "엉뚱한동화극장_마블 03 캡틴 아메리카 (영상)_v2.2.mp4", "21": "엉뚱한동화극장_마블 03 캡틴 아메리카 (영상)_v2.1.mp4"}.get(
    os.environ.get("VER", "22"), "엉뚱한동화극장_마블 03 캡틴 아메리카 (영상)_v2.mp4"))
V22 = os.environ.get("VER", "22") == "22"
V21 = True
SPR = os.path.join(HERE, "out", "sprites")
W, H, FPS, SR, PX = 1920, 1080, 30, 44100, 10
tl = json.load(open(os.path.join(REC, "timeline.json"), encoding="utf-8"))
DUR = tl["duration"]

# ---------------------------------------------------------------- 문장 → 컷 (5~12초, 같은 타임라인 장면 안에서 묶고, 넘치면 나눔)
S = []
for sc in tl["scenes"]:
    for l in sc["lines"]:
        ps = sentences(l["text"]); tot = sum(len(p) for p in ps); k = 0
        for p in ps:
            a = l["start"] + (l["end"] - l["start"]) * k / tot; k += len(p)
            S.append([sc["scene"], a, l["start"] + (l["end"] - l["start"]) * k / tot, p])

def make_cuts():
    cuts = []
    for s in S:
        if cuts and cuts[-1]["sc"] == s[0] and s[2] - cuts[-1]["a"] <= 10.5: cuts[-1]["b"] = s[2]; cuts[-1]["s"].append(s)
        else: cuts.append({"sc": s[0], "a": s[1], "b": s[2], "s": [s]})
    out = []
    for c in cuts:
        if out and c["b"] - c["a"] < 4.5 and out[-1]["sc"] == c["sc"]:
            m = out[-1]; m["b"] = c["b"]; m["s"] += c["s"]
            if m["b"] - m["a"] > 12:                       # 너무 길면 가운데 문장 경계에서 둘로
                mid = (m["a"] + m["b"]) / 2; i = min(range(1, len(m["s"])), key=lambda j: abs(m["s"][j][1] - mid))
                out[-1] = {"sc": m["sc"], "a": m["a"], "b": m["s"][i][1], "s": m["s"][:i]}
                out.append({"sc": m["sc"], "a": m["s"][i][1], "b": m["b"], "s": m["s"][i:]})
        else: out.append(c)
    out[0]["a"] = 0.0
    for i in range(len(out) - 1): out[i]["b"] = out[i + 1]["a"]          # 빈 구간 0
    out[-1]["b"] = DUR
    res = []
    for m in out:                                                        # 12초를 넘는 컷은 가운데 문장 경계에서 나눔
        if m["b"] - m["a"] > 12 and len(m["s"]) > 1:
            mid = (m["a"] + m["b"]) / 2; i = min(range(1, len(m["s"])), key=lambda j: abs(m["s"][j][1] - mid))
            res += [{"sc": m["sc"], "a": m["a"], "b": m["s"][i][1], "s": m["s"][:i]}, {"sc": m["sc"], "a": m["s"][i][1], "b": m["b"], "s": m["s"][i:]}]
        else: res.append(m)
    return res
CUTS = make_cuts()

# ---------------------------------------------------------------- 그림 재료
_img = {}
def img(name):
    if name not in _img: _img[name] = Image.open(os.path.join(SPR, name + ".png")).convert("RGBA")
    return _img[name]
def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, x): return a + (b - a) * x
COL = {"k": "#1b1630", "w": "#f4f0ff", "W": "#c9c3dc", "y": "#f4c430", "f": "#ffcf4a", "F": "#ff8a2a", "r": "#e23a3a", "R": "#9e1f2a",
       "b": "#2f5fb8", "B": "#1d3c7a", "n": "#5c86d8", "c": "#9fe7ff", "C": "#ffffff", "i": "#e8f4ff", "I": "#9fb8d8", "g": "#3fae5a",
       "G": "#22743c", "e": "#7a7a8a", "K": "#3a3350", "D": "#4a4a5e", "d": "#2b2b38", "v": "#8c5ad8", "V": "#c9a6ff", "j": "#6b4a2a",
       "x": "#b8864a", "X": "#8a6030", "a": "#ff9ec4", "m": "#c0283c", "o": "#ff7b2e", "s": "#f2c79a", "z": "#141024", "t": "#3c7a3c"}
def C(k): return COL.get(k, k)

_big = {}
def stamp(cv, name, x, y, flip=False, rot=0, live=None):
    im = img(name)
    if V21 and im.size == (50, 50):                     # V2.1: 인물을 1.2배로 (발은 같은 자리)
        if name not in _big: _big[name] = im.resize((60, 60), Image.NEAREST)
        im = _big[name]; x -= 5; y -= 10
        if live is not None:                             # 숨쉬기 1~2px + 좌우로 살짝
            T, ph = live; y += round(math.sin(T * 2 * math.pi * 0.9 + ph) * 1.2); x += round(math.sin(T * 2 * math.pi * 0.35 + ph * 1.7) * 1.4)
    if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    if rot: im = im.rotate(rot, expand=True)
    cv.alpha_composite(im, (int(round(x)), int(round(y))))

# 인물 트랙: [(t, x, y, 자세), ...]. 자세: "stv_s" 같은 스프라이트, "walk:stv"·"run:cap"(움직이는 동안 다리 교대),
# "tum:soldier_dizzy"(데굴데굴), "lie:steve_down"(누움), 끝에 "!" 는 좌우 뒤집기, None 은 안 보임
def actor(cv, T, k, keys):
    if k < keys[0][0]: return
    i = max(j for j in range(len(keys)) if keys[j][0] <= k)
    t0, x0, y0, pose = keys[i]
    if i + 1 < len(keys):
        t1, x1, y1, _ = keys[i + 1]; u = ease((k - t0) / max(1e-6, t1 - t0)); x, y = lerp(x0, x1, u), lerp(y0, y1, u); moving = abs(x1 - x0) > 0.5
    else: x, y, moving, x1 = x0, y0, False, x0
    if pose is None: return
    flip = pose.endswith("!"); pose = pose.rstrip("!")
    if ":" in pose:
        kind, who = pose.split(":")
        if kind == "walk": name = (who + ("_w1" if int(T * 6) % 2 else "_w2")) if moving else who + "_s"; flip = flip or (moving and x1 < x0)
        elif kind == "run": name = ("cap_run1" if int(T * 8) % 2 else "cap_run2") if moving else "cap_stand"; flip = flip or (moving and x1 < x0)
        elif kind == "tum": stamp(cv, who, x, y, flip, [90, 180, 270, 0][int(T * 10) % 4]); return
        elif kind == "lie": stamp(cv, who, x, y + 12, flip, 90 if not flip else -90); return
        else: name = who
    else: name = pose
    stamp(cv, name, x, y, flip, live=(T, (hash(name) % 7) * 0.9 + keys[0][1] * 0.05))

# ---------------------------------------------------------------- 소품·효과 (모두 그 자리에서만 그린다: 화면 플래시 없음)
def burst(d, x, y, r, col="f"):
    for j in range(8):
        a = j * math.pi / 4; d.line((x, y, x + math.cos(a) * r, y + math.sin(a) * r), fill=C(col if j % 2 else "w"))
def twinkle(d, x, y, col="f"):
    for dx, dy in [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)]: d.point((x + dx, y + dy), fill=C(col))
def orbit_stars(d, x, y, T):
    for j in range(3):
        a = T * 7 + j * 2.1; d.point((round(x + math.cos(a) * 7), round(y + math.sin(a) * 2)), fill=C("f" if j % 2 else "y"))

def fx(cv, d, T, k, e, a, b):
    kind = e[0]
    if kind == "pow":          # ("pow", t, x, y, col) 0.2초
        dt = T - (a + e[1] * (b - a))
        if 0 <= dt < 0.2: burst(d, e[2], e[3], 5 + dt * 20, e[4] if len(e) > 4 else "f")
    elif kind == "stars":      # ("stars", t0, t1, x, y)
        if e[1] <= k < e[2]: orbit_stars(d, e[3], e[4], T)
    elif kind == "tw":         # ("tw", t, x, y)
        dt = T - (a + e[1] * (b - a))
        if 0 <= dt < 0.3: twinkle(d, e[2], e[3] - int(dt * 10))
    elif kind == "snow":
        for j in range(40): d.point(((j * 37 + T * (6 + j % 3) * 4) % 192, (j * 23 + T * 18) % 108), fill=C("w"))
    elif kind == "clouds":     # 구름이 흘러감 (비행 중)
        for j in range(6):
            x = ((j * 47 - T * 30) % 260) - 30; y = 70 + (j % 3) * 10; d.ellipse((x - 22, y - 7, x + 22, y + 7), fill=C("e"))
    elif kind == "text":       # ("text", t0, t1, x, y, str, col)
        if e[1] <= k < e[2]: d.text((e[3], e[4]), e[5], fill=C(e[6]))
    elif kind == "glow":       # ("glow", t0, t1, x, y, r0, r1, col)
        if e[1] <= k < e[2]:
            u = (k - e[1]) / (e[2] - e[1]); r = lerp(e[5], e[6], u) + (int(T * 8) % 2)
            d.ellipse((e[3] - r, e[4] - r * 0.7, e[3] + r, e[4] + r * 0.7), outline=C(e[7]))
            d.ellipse((e[3] - r * 0.5, e[4] - r * 0.35, e[3] + r * 0.5, e[4] + r * 0.35), outline=C("C"))
    elif kind == "proj":       # ("proj", t0, t1, x0, y0, x1, y1, what, arc)
        if e[1] <= k < e[2]:
            u = (k - e[1]) / (e[2] - e[1]); x = lerp(e[3], e[5], u); y = lerp(e[4], e[6], u) - math.sin(u * math.pi) * (e[8] if len(e) > 8 else 0)
            w = e[7]
            if w == "ray": d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=C("c")); d.line((x + 3, y, x + 7, y), fill=C("n"))
            elif w == "bomb": d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=C("k")); d.point((x + 2, y - 5), fill=C("F" if int(T * 10) % 2 else "f"))
            elif w == "cube": cube(d, x, y, T)
            else: stamp(cv, w, x, y)
    elif kind == "prop":       # ("prop", t0, t1, 이름, x, y, ...)
        if e[1] <= k < e[2]: PROPS[e[3]](cv, d, e[4], e[5], (k - e[1]) / max(1e-6, e[2] - e[1]), T, *e[6:])
    elif kind == "bubble":     # ("bubble", t0, t1, x, y, str)  말풍선
        if e[1] <= k < e[2]:
            w = 6 * len(e[5]) + 6; d.rounded_rectangle((e[3], e[4], e[3] + w, e[4] + 11), 3, fill=C("w"), outline=C("k")); d.text((e[3] + 3, e[4] + 1), e[5], fill=C("k"))

def cube(d, x, y, T):
    d.rectangle((x - 4, y - 4, x + 4, y + 4), fill=C("c")); d.rectangle((x - 3, y - 3, x + 3, y + 3), fill=C("n")); d.rectangle((x - 1, y - 1, x, y), fill=C("C" if int(T * 6) % 2 else "c"))
def P_pod(cv, d, x, y, u, T, state="closed"):
    d.rectangle((x, y, x + 34, y + 70), fill=C("e")); glow = C("c") if state != "glow" else C("C" if int(T * 8) % 2 else "c")
    d.rectangle((x + 3, y + 3, x + 31, y + 67), fill=glow if state != "dark" else C("n"))
    if state == "open": d.rectangle((x + 3, y + 3, x + 8, y + 67), fill=C("W")); d.rectangle((x + 26, y + 3, x + 31, y + 67), fill=C("W"))
def P_desk(cv, d, x, y, u, T): d.rectangle((x, y, x + 70, y + 30), fill=C("j")); d.line((x, y, x + 70, y), fill=C("x"))
def P_xmarks(cv, d, x, y, u, T, n0=1, n1=1):
    n = int(round(lerp(n0, n1, min(1, u * 1.3))))
    for j in range(n): xx = x + j * 18; d.rectangle((xx, y, xx + 14, y + 12), fill=C("w")); d.line((xx + 2, y + 2, xx + 12, y + 10), fill=C("r"), width=2); d.line((xx + 12, y + 2, xx + 2, y + 10), fill=C("r"), width=2)
def P_clock(cv, d, x, y, u, T):
    d.ellipse((x - 20, y - 20, x + 20, y + 20), fill=C("w"), outline=C("k")); a = -T * 4; b = -T * 0.5
    d.line((x, y, x + math.cos(a) * 16, y + math.sin(a) * 16), fill=C("k"), width=2); d.line((x, y, x + math.cos(b) * 10, y + math.sin(b) * 10), fill=C("r"), width=2)
def P_plane(cv, d, x, y, u, T, big=False):
    s = 2 if big else 1
    d.polygon([(x, y + 6 * s), (x + 50 * s, y + 2 * s), (x + 56 * s, y + 6 * s), (x + 50 * s, y + 10 * s)], fill=C("e"))
    d.polygon([(x + 22 * s, y + 6 * s), (x + 32 * s, y - 6 * s), (x + 38 * s, y - 6 * s), (x + 34 * s, y + 6 * s)], fill=C("W"))
    d.rectangle((x + 40 * s, y + 3 * s, x + 46 * s, y + 5 * s), fill=C("c")); d.line((x + 57 * s, y + (3 if int(T * 12) % 2 else 8) * s, x + 57 * s, y + (9 if int(T * 12) % 2 else 2) * s), fill=C("W"))
def P_bed(cv, d, x, y, u, T): d.rectangle((x, y, x + 40, y + 8), fill=C("w")); d.rectangle((x, y + 8, x + 3, y + 18), fill=C("e")); d.rectangle((x + 37, y + 8, x + 40, y + 18), fill=C("e"))
def P_bars(cv, d, x, y, u, T, up=0):
    lift = int(up * 50)
    for xx in range(x, x + 80, 8): d.line((xx, y - lift, xx, y + 56 - lift), fill=C("W"))
def P_box(cv, d, x, y, u, T, open_=False):
    d.rectangle((x, y, x + 20, y + 14), fill=C("x")); d.line((x, y + 7, x + 20, y + 7), fill=C("r"))
    if open_: d.rectangle((x - 2, y - 4, x + 22, y - 1), fill=C("X"))
def P_crate(cv, d, x, y, u, T): d.rectangle((x, y, x + 22, y + 16), fill=C("X")); d.line((x, y, x + 22, y + 16), fill=C("j")); d.line((x + 22, y, x, y + 16), fill=C("j"))
def P_vial(cv, d, x, y, u, T, broken=False):
    if broken:
        d.ellipse((x - 8, y + 2, x + 8, y + 5), fill=C("c")); [d.point((x + dx, y - abs(dx) // 2), fill=C("w")) for dx in (-6, -3, 3, 6)]
    else: d.rectangle((x, y, x + 3, y + 6), fill=C("c")); d.point((x + 1, y + 1), fill=C("C"))
def P_car(cv, d, x, y, u, T, col="r"):
    xx = x + u * 260 - 60; d.rectangle((xx, y, xx + 30, y + 8), fill=C(col)); d.rectangle((xx + 6, y - 5, xx + 22, y), fill=C("c"))
    d.ellipse((xx + 3, y + 5, xx + 9, y + 11), fill=C("k")); d.ellipse((xx + 21, y + 5, xx + 27, y + 11), fill=C("k"))
def P_billboards(cv, d, x, y, u, T):
    for i in range(8):
        h = 60 + (i * 17) % 30; d.rectangle((i * 24 + 3, 96 - h + 6, i * 24 + 18, 96 - h + 17), fill=C("rngfvo"[(i + int(T / 1.5)) % 6]))
def P_count(cv, d, x, y, u, T, n0=0, n1=70):
    d.rectangle((x - 2, y - 2, x + 40, y + 14), fill=C("k")); d.text((x + 4, y + 2), f"{int(lerp(n0, n1, u))} YEARS", fill=C("f"))
def P_icebox(cv, d, x, y, u, T):
    d.rectangle((x, y, x + 90, y + 40), fill=C("I")); d.rectangle((x + 2, y + 2, x + 88, y + 38), fill=C("i"))
def P_ice_over(cv, d, x, y, u, T):     # 얼음 위 반짝임이 지나감 (인물 위에 얇게)
    gx = x + 2 + (T * 30) % 86; d.line((gx, y + 3, gx, y + 11), fill=C("w")); d.line((gx + 1, y + 5, gx + 1, y + 9), fill=C("w"))
def P_zzz(cv, d, x, y, u, T):
    for j in range(3): p = (T * 6 + j * 4) % 12; d.text((x + j * 5, y - p * 2), "Z", fill=C("w"))
def P_heart(cv, d, x, y, u, T, s=1.0):
    r = 3 + u * 4 * s; d.ellipse((x - r, y - r, x, y), fill=C("r")); d.ellipse((x, y - r, x + r, y), fill=C("r")); d.polygon([(x - r, y - r / 2), (x + r, y - r / 2), (x, y + r)], fill=C("r"))
def P_puff(cv, d, x, y, u, T):
    r = 3 + u * 8; d.ellipse((x - r, y - r * 0.6, x + r, y + r * 0.6), outline=C("W"))
def P_cells(cv, d, x, y, u, T, poke=0.0, sugar=0.0):
    for j in range(5):
        cx, cy = 24 + j * 36, 60 + (j % 2) * 8; wob = int(poke * 2 * math.sin(T * 20 + j))
        d.ellipse((cx - 14 - wob, cy - 14 + wob, cx + 14 + wob, cy + 14 - wob), fill=C("t"), outline=C("g")); d.ellipse((cx - 4, cy - 4, cx + 4, cy + 4), fill=C("G"))
        if sugar > 0:
            for q in range(int(sugar * 4)): d.rectangle((cx - 9 + q * 5, cy - 9, cx - 6 + q * 5, cy - 6), fill=C("w"))
def P_crystals(cv, d, x, y, u, T, grow=1.0, round_=0.0):
    for j in range(5):
        cx, cy = 40 + j * 36, 32 + (j % 2) * 6; s = 2 + grow * u * 9
        if round_ > 0: d.ellipse((cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2), outline=C("c"))
        else:
            for q in range(6): a = q * math.pi / 3; d.line((cx, cy, cx + math.cos(a) * s, cy + math.sin(a) * s), fill=C("c"))
def P_frogice(cv, d, x, y, u, T, grow=1.0):
    h = int(22 * grow); d.rectangle((x - 4, y + 18 - h, x + 26, y + 18), outline=C("c"))
def P_sun(cv, d, x, y, u, T, y1=20):
    yy = lerp(y, y1, ease(u)); d.ellipse((x - 9, yy - 9, x + 9, yy + 9), fill=C("f"))
def P_sugar(cv, d, x, y, u, T):
    for j in range(5): yy = y + (int(T * 4 + j) % 2); d.rectangle((x + j * 26, yy, x + j * 26 + 8, yy + 8), fill=C("w")); d.rectangle((x + j * 26 + 1, yy + 1, x + j * 26 + 7, yy + 7), fill=C("W"))
def P_cooler(cv, d, x, y, u, T): d.rectangle((x, y, x + 34, y + 26), fill=C("w")); d.rectangle((x + 2, y + 2, x + 32, y + 6), fill=C("c")); P_crystals(cv, d, 0, 0, 1, T) if False else None; d.text((x + 8, y + 10), "*", fill=C("n"))
def P_sil(cv, d, x, y, u, T, col="r", hair=None):
    if u <= 0: return
    d.rectangle((x, y + 8, x + 18, y + 46), fill=C(col)); d.ellipse((x + 1, y - 6, x + 17, y + 10), fill=C(col))
    if hair: d.rectangle((x + 1, y - 8, x + 17, y - 2), fill=C(hair))
def P_weapon(cv, d, x, y, u, T):
    d.rectangle((x, y, x + 40, y + 16), fill=C("D")); d.rectangle((x + 40, y + 4, x + 60, y + 10), fill=C("e")); r = 2 + (T * 6) % 5
    d.ellipse((x + 60 - r, y + 7 - r, x + 60 + r, y + 7 + r), outline=C("c"))
def P_city_far(cv, d, x, y, u, T):
    for j in range(5): h = 10 + (j * 7) % 12 + int(u * 8); d.rectangle((x + j * 9, y - h, x + j * 9 + 7, y), fill=C("D"))
def P_hole(cv, d, x, y, u, T): d.ellipse((x - 8, y - 2, x + 8, y + 3), fill=C("k"))
def P_hats(cv, d, x, y, u, T):
    for xx in (x, y): d.rectangle((xx + 14, 50, xx + 30, 54), fill=C("r")); d.rectangle((xx + 18, 46, xx + 26, 50), fill=C("r"))
PROPS = {n[2:]: f for n, f in list(globals().items()) if n.startswith("P_")}

# ---------------------------------------------------------------- 컷 69개: 문장이 말하는 걸 보여 주고, 컷 안에서 동작이 이어진다
G = 48            # 서 있는 인물의 y (발이 땅에)
SPECS = [
 # 1장면 인트로
 dict(bg="bg_title", a=[[(0, -46, G, "run:cap"), (0.4, 72, G, "run:cap"), (0.5, 72, G, "cap_stand"), (0.62, 72, G, "cap_hero")], [(0.7, 8, G, "bky_u")], [(0.8, 136, G, "peg_u!")]],
      fx=[("tw", 0.65, 88, 38), ("pow", 0.7, 30, 92, "W"), ("pow", 0.8, 160, 92, "W")], sfx=[(0.62, "ting"), (0.7, "pop"), (0.8, "pop")]),
 dict(bg="bg_title", a=[[(0, 40, G, "cap_stand"), (0.2, 40, G, "cap_wind"), (0.3, 40, G, "cap_throw"), (0.72, 40, G, "cap_catch"), (0.85, 40, G, "cap_hero")]],
      fx=[("proj", 0.3, 0.5, 72, 64, 160, 40, "shield_spin", 20), ("proj", 0.5, 0.72, 160, 40, 62, 36, "shield_spin", 14), ("tw", 0.73, 60, 34)], sfx=[(0.5, "ting"), (0.72, "clang")]),
 dict(bg="bg_night", a=[[(0.65, 120, G, "stv_s"), (0.85, 120, G, "stv_u")]], fx=[("prop", 0, 0.7, "clock", 96, 50), ("pow", 0.66, 140, 92, "W")], sfx=[(0.66, "pop")]),
 # 2장면 브루클린
 dict(bg="bg_city", a=[[(0, -46, G, "walk:off"), (1, 150, G, "walk:off")], [(0.1, -46, G, "walk:off"), (1, 120, G, "walk:off")]], fx=[("text", 0.5, 1, 70, 4, "BROOKLYN", "w")], sfx=[]),
 dict(bg="bg_city", a=[[(0, 192 - 50, G, "walk:stv"), (0.4, 80, G, "walk:stv"), (0.45, 80, G, "stv_s"), (0.6, 80, G + 1, "stv_s"), (0.65, 80, G, "stv_s"), (0.8, 80, G + 1, "stv_t")]],
      fx=[("prop", 0.55, 0.7, "puff", 108, 64), ("prop", 0.75, 0.9, "puff", 108, 64)], sfx=[(0.6, "pop"), (0.78, "pop")]),
 dict(bg="bg_cinema", a=[[(0, 130, G, "bly_t!")], [(0, 100, G, "boy")], [(0, -46, G, "walk:stv"), (0.5, 50, G, "walk:stv"), (0.55, 50, G, "stv_s"), (0.75, 50, G, "stv_u")]],
      fx=[("bubble", 0.78, 1, 40, 30, "STOP!")], sfx=[(0.75, "pop")]),
 dict(bg="bg_city", a=[[(0, 110, G, "bly_s!"), (0.1, 110, G, "bly_t!"), (0.55, 110, G, "bly_t!"), (0.62, 110, G, "bly_s!")],
                       [(0, 60, G, "stv_s"), (0.12, 46, G, "lie:steve_down"), (0.42, 58, G, "steve_stand"), (0.6, 46, G, "lie:steve_down"), (0.78, 58, G, "steve_stand"), (0.9, 62, G, "steve_fist")]],
      fx=[("pow", 0.12, 70, 92, "W"), ("stars", 0.15, 0.4, 66, 64), ("pow", 0.6, 70, 92, "W"), ("stars", 0.62, 0.78, 66, 64)], sfx=[(0.12, "boing"), (0.42, "pop"), (0.6, "boing"), (0.78, "pop")]),
 dict(bg="bg_city", a=[[(0, 50, G, "steve_stand"), (0.3, 70, G, "steve_stand"), (0.4, 70, G, "steve_fist")], [(0, 120, G, "bly_s!"), (0.5, 120, G, "bly_s!"), (1, 150, G, "walk:bly")]],
      fx=[("tw", 0.4, 86, 40)], sfx=[(0.4, "pop")]),
 # 3장면 버키, 입대
 dict(bg="bg_city", a=[[(0, 40, G, "stv_s"), (0.65, 40, G, "stv_u")], [(0, 192 - 50, G, "walk:bky!"), (0.45, 96, G, "walk:bky"), (0.5, 96, G, "bky_u!")]], fx=[("tw", 0.55, 110, 40)], sfx=[(0.5, "pop")]),
 dict(bg="bg_city", a=[[(0, 96, G, "bky_t!"), (0.25, 96, G, "bky_u!"), (0.4, 96, G, "walk:bky"), (0.9, 160, G, "walk:bky"), (0.92, 160, G, "bky_u!")], [(0, 40, G, "stv_s"), (0.7, 40, G, "stv_u")]], fx=[], sfx=[(0.7, "pop")]),
 dict(bg="bg_office", a=[[(0, 130, G - 22, "off_s!")], [(0, -46, G, "walk:stv"), (0.35, 76, G, "walk:stv"), (0.4, 76, G, "stv_t"), (0.65, 76, G, "stv_s")]],
      fx=[("prop", 0, 1, "desk", 112, 66), ("prop", 0.55, 1, "xmarks", 120, 54, 1, 1), ("pow", 0.55, 127, 60, "r")], sfx=[(0.55, "pop")]),
 dict(bg="bg_office", a=[[(0, 130, G - 22, "off_s!"), (0.5, 130, G - 22, "off_t!")], [(0, 76, G, "stv_t"), (0.3, 70, G, "stv_s"), (0.4, 76, G, "stv_t"), (0.7, 76, G, "stv_s")]],
      fx=[("prop", 0, 1, "desk", 112, 66), ("prop", 0, 1, "xmarks", 10, 44, 2, 5)], sfx=[(0.2, "pop"), (0.45, "pop"), (0.7, "pop")]),
 # 4장면 에르스킨 박사
 dict(bg="bg_office", a=[[(0, 50, G, "stv_s")], [(0, 192 - 50, G, "walk:ers!"), (0.45, 100, G, "walk:ers!"), (0.5, 100, G, "ers_s!"), (0.75, 100, G, "ers_t!")]], fx=[("bubble", 0.78, 1, 100, 30, "?")], sfx=[]),
 dict(bg="bg_office", a=[[(0, 100, G, "ers_t!"), (0.35, 100, G, "ers_s!")], [(0, 50, G, "stv_s"), (0.4, 50, G, "stv_t")]], fx=[("bubble", 0, 0.35, 100, 30, "WHY?"), ("prop", 0.45, 1, "heart", 72, 66)], sfx=[]),
 dict(bg="bg_office", a=[[(0, 50, G, "stv_t"), (0.5, 50, G, "stv_s")], [(0, 100, G, "ers_s!"), (0.55, 100, G + 2, "ers_s!"), (0.65, 100, G, "ers_s!"), (0.75, 100, G + 2, "ers_s!"), (0.85, 100, G, "ers_u!")]],
      fx=[("tw", 0.85, 116, 40)], sfx=[(0.85, "pop")]),
 dict(bg="bg_lab", a=[[(0, -46, G, "walk:ers"), (0.4, 40, G, "walk:ers"), (0.45, 40, G, "ers_t")]], fx=[("prop", 0, 1, "pod", 100, 26, "glow"), ("prop", 0.6, 1, "heart", 80, 50)], sfx=[(0.6, "power")]),
 # 5장면 훈련장
 dict(bg="bg_field", a=[[(0, 140, G, "off_s!"), (0.3, 140, G, "off_u!"), (0.45, 140, G, "off_s!")], [(0, 30, G, "off_s")], [(0, 70, G, "stv_s")]],
      fx=[("proj", 0.35, 0.7, 150, 60, 100, 90, "bomb", 26), ("prop", 0.7, 1, "puff", 100, 92)], sfx=[(0.7, "bonk")]),
 dict(bg="bg_field", a=[[(0, 30, G, "off_s"), (0.15, 30, G, "walk:off"), (0.5, 2, G, "walk:off"), (0.55, 2, G, "off_u")], [(0, 136, G, "off_s!"), (0.15, 136, G, "walk:off"), (0.5, 142, G, "walk:off"), (0.55, 142, G, "off_u!")],
                       [(0, 60, G, "stv_s"), (0.6, 60, G, "stv_s"), (0.66, 74, G, "lie:steve_down")]],
      fx=[("proj", 0, 0.66, 100, 90, 100, 90, "bomb", 0), ("pow", 0.66, 100, 92, "W")], sfx=[(0.66, "boing")]),
 dict(bg="bg_field", a=[[(0, 74, G, "lie:steve_down"), (0.3, 80, G, "steve_stand")], [(0, 2, G, "off_u")], [(0, 142, G, "off_u!")], [(0.35, 192 - 50, G, "walk:ers!"), (0.6, 120, G, "walk:ers!"), (0.65, 120, G, "ers_u!")]],
      fx=[("prop", 0.05, 0.3, "puff", 100, 90), ("tw", 0.7, 136, 40), ("bubble", 0.75, 1, 116, 28, "YES!")], sfx=[(0.1, "pop"), (0.7, "ting")]),
 # 6장면 실험·변신
 dict(bg="bg_lab", a=[[(0, -46, G, "walk:stv"), (0.5, 92, G, "walk:stv"), (0.55, 92, G, "stv_s"), (0.8, 92, G, None)]], fx=[("prop", 0, 0.8, "pod", 100, 26, "open"), ("prop", 0.8, 1, "pod", 100, 26, "dark")], sfx=[(0.8, "bonk")]),
 dict(bg="bg_lab", a=[[(0, 192 - 50, G, "walk:how!"), (0.45, 140, G, "walk:how!"), (0.5, 140, G, "how_s!"), (0.65, 140, G, "how_u!")], [(0, 20, G, "ers_s")]],
      fx=[("prop", 0, 1, "pod", 100, 26, "dark"), ("text", 0.6, 1, 120, 30, "HOWARD", "f")], sfx=[(0.65, "pop")]),
 dict(bg="bg_lab", a=[[(0, 140, G, "how_t!"), (0.3, 140, G, "how_u!"), (0.45, 140, G, "how_t!")], [(0, 20, G, "ers_s"), (0.5, 56, G, "ers_t")]],
      fx=[("prop", 0, 0.75, "pod", 100, 26, "dark"), ("prop", 0.75, 1, "pod", 100, 26, "glow"), ("proj", 0.5, 0.75, 92, 70, 104, 60, "shield_s", 0)], sfx=[(0.75, "power")]),
 dict(bg="bg_lab", a=[[(0, 20, G, "ers_s"), (0.7, 20, G, "ers_u")], [(0, 150, G, "peg_s!"), (0.72, 150, G, "peg_u!")], [(0.62, 92, G - 2, "cap_flex")]],
      fx=[("prop", 0, 0.6, "pod", 100, 26, "glow"), ("glow", 0.1, 0.6, 117, 60, 10, 30, "c"), ("prop", 0.6, 1, "pod", 100, 26, "open"), ("tw", 0.65, 108, 30), ("tw", 0.75, 124, 44)], sfx=[(0.1, "power"), (0.6, "pop"), (0.72, "pop")]),
 dict(bg="bg_lab", a=[[(0, 92, G, "cap_flex"), (0.25, 92, G, "run:cap"), (0.55, 10, G, "run:cap"), (0.6, 10, G, "cap_flex"), (0.9, 10, G, "cap_hero")]],
      fx=[("pow", 0.4, 60, 94, "W"), ("prop", 0.6, 1, "crate", 22, 20)], sfx=[(0.6, "pop"), (0.9, "ting")]),
 # 7장면 첩자, 박사와 작별
 dict(bg="bg_lab", a=[[(0, 40, G, "cap_stand")], [(0, 120, G, "spy_s"), (0.3, 120, G, "spy_t"), (0.35, 120, G, "walk:spy"), (1, 150, G, "walk:spy")]],
      fx=[("prop", 0, 0.32, "vial", 150, 66), ("bubble", 0.5, 1, 36, 26, "!")], sfx=[(0.32, "pop")]),
 dict(bg="bg_street", a=[[(0, 80, G, "walk:spy"), (0.5, 130, G, "walk:spy"), (0.55, 130, G, "tum:soldier_dizzy"), (0.7, 136, G, "spy_s")], [(0, -10, G, "run:cap"), (0.5, 100, G, "run:cap"), (0.55, 100, G, "cap_block")]],
      fx=[("pow", 0.55, 130, 70), ("stars", 0.6, 1, 150, 52), ("prop", 0.6, 1, "vial", 120, 92, True)], sfx=[(0.55, "bonk"), (0.6, "ting")]),
 dict(bg="bg_night", a=[[(0, 70, G, "lie:ers_s")], [(0, 40, G, "cap_t")]], fx=[("tw", 0.2, 96, 70), ("tw", 0.45, 100, 56), ("tw", 0.7, 104, 40), ("tw", 0.9, 108, 26)], sfx=[]),
 dict(bg="bg_night", a=[[(0, 70, G, "lie:ers_s")], [(0, 40, G, "cap_t"), (0.6, 40, G, "cap_s")]], fx=[("prop", 0.2, 1, "heart", 70, 74, 1.3)], sfx=[(0.6, "ting")]),
 # 8장면 공연
 dict(bg="bg_office", a=[[(0, 50, G, "cap_t"), (0.5, 50, G, "cap_s")], [(0, 130, G - 22, "off_s!"), (0.4, 130, G - 22, "off_t!")]],
      fx=[("prop", 0, 1, "desk", 112, 66), ("bubble", 0.55, 1, 120, 20, "SHOW!")], sfx=[]),
 dict(bg="bg_stage", a=[[(0.3, -46, 30, "walk:cap"), (0.6, 72, 30, "walk:cap"), (0.65, 72, 30, "cap_stand"), (0.75, 72, 30, "cap_hero")]],
      fx=[("prop", 0, 0.3, "bars", 0, 0, 0), ("tw", 0.78, 88, 22), ("tw", 0.85, 60, 30)], sfx=[(0.75, "ting")]),
 dict(bg="bg_stage", a=[[(0, 72, 30, "cap_hero"), (0.15, 72, 28, "cap_flex"), (0.3, 72, 30, "cap_stand"), (0.45, 72, 28, "cap_hero"), (0.6, 72, 30, "cap_s")]],
      fx=[("bubble", 0.7, 1, 98, 16, "...")], sfx=[]),
 # 9장면 소식, 출발, 펙기
 dict(bg="bg_tent", a=[[(0, 40, G, "cap_s")], [(0, 192 - 50, G, "walk:peg!"), (0.4, 100, G, "walk:peg!"), (0.45, 100, G, "peg_t!")]], fx=[("bubble", 0.6, 1, 44, 26, "!")], sfx=[(0.6, "pop")]),
 dict(bg="bg_sky", a=[], fx=[("clouds",), ("prop", 0, 1, "plane", 10, 30)] , sfx=[]),
 dict(bg="bg_tent", a=[[(0, -46, G, "walk:peg"), (0.4, 72, G, "walk:peg"), (0.45, 72, G, "peg_s"), (0.6, 72, G, "peg_u")]], fx=[("prop", 0.65, 1, "heart", 96, 40)], sfx=[(0.6, "pop")]),
 # 10장면 구출
 dict(bg="bg_cells", a=[[(0.4, 6, G, "off_u"), (0.6, 30, G, "off_u")], [(0, 130, G, "run:cap!"), (0.3, 90, G, "run:cap"), (0.35, 90, G, "cap_block!"), (0.7, 90, G, "run:cap"), (1, 140, G, "run:cap")]],
      fx=[("prop", 0, 0.35, "bars", 0, 40, 0), ("prop", 0.35, 0.5, "bars", 0, 40, 0.5), ("pow", 0.35, 78, 60)], sfx=[(0.35, "clang"), (0.45, "pop")]),
 dict(bg="bg_base", a=[[(0, 130, G, "bucky_tied!"), (0.25, 130, G, "bky_t!"), (0.55, 130, G, "bky_u!")], [(0, 80, G, "cap_stand"), (0.6, 80, G, "cap_hero")]],
      fx=[("prop", 0, 1, "bed", 130, 80), ("pow", 0.25, 150, 70, "x"), ("tw", 0.65, 96, 40)], sfx=[(0.25, "pop"), (0.65, "ting")]),
 # 11장면 레드 스컬, 테서랙트
 dict(bg="bg_base", a=[[(0, 40, G, "cap_stand")], [(0, 192 - 50, G, "walk:skl!"), (0.5, 110, G, "walk:skl!"), (0.55, 110, G, "skull_hold!"), (0.7, 110, G, "skull_laugh!")]], fx=[], sfx=[]),
 dict(bg="bg_lab", a=[[(0, 72, G, "skull_hold")]], fx=[("glow", 0.2, 0.8, 96, 60, 8, 22, "r")], sfx=[(0.2, "power")]),
 dict(bg="bg_base", a=[[(0, 40, G, "cap_stand")], [(0, 110, G, "skull_hold!"), (0.3, 90, G, "walk:skl!"), (0.5, 90, G, "skl_t!")]], fx=[("bubble", 0.55, 1, 96, 26, "YOU TOO?")], sfx=[]),
 dict(bg="bg_base", a=[[(0, 72, G, "skull_hold"), (0.15, 72, G, "skull_laugh")], [(0.55, 6, G, "soldier_salute")], [(0.6, 140, G, "soldier_salute!")]],
      fx=[("glow", 0.2, 1, 88, 60, 10, 26, "n"), ("pow", 0.55, 30, 92, "W"), ("pow", 0.6, 164, 92, "W")], sfx=[(0.55, "pop"), (0.6, "pop")]),
 dict(bg="bg_micro", a=[], fx=[("proj", 0, 1, 96, 54, 96, 54, "cube", 0), ("glow", 0, 1, 96, 54, 10, 40, "n"), ("proj", 0.3, 0.7, 10, 10, 180, 30, "ray", 0)], sfx=[(0.1, "power")]),
 dict(bg="bg_base", a=[[(0, 20, G, "skl_t"), (0.6, 20, G, "skull_laugh")]], fx=[("prop", 0, 1, "weapon", 90, 60), ("glow", 0.4, 1, 150, 67, 4, 16, "c")], sfx=[(0.4, "power")]),
 dict(bg="bg_micro", a=[], fx=[("proj", 0, 1, 96, 50, 96, 50, "cube", 0), ("glow", 0, 1, 96, 50, 8, 26, "c"), ("bubble", 0.5, 1, 108, 30, "?"), ("tw", 0.3, 80, 40), ("tw", 0.6, 112, 60)], sfx=[(0.5, "ting")]),
 # 12장면 방패, 특공대
 dict(bg="bg_lab", a=[[(0, -46, G, "walk:cap"), (0.4, 50, G, "walk:cap"), (0.45, 50, G, "cap_stand")], [(0.3, 192 - 50, G, "walk:how!"), (0.7, 120, G, "walk:how!"), (0.75, 120, G, "how_t!")]],
      fx=[("prop", 0.75, 1, "box", 110, 80)], sfx=[]),
 dict(bg="bg_lab", a=[[(0, 120, G, "how_t!"), (0.55, 120, G, "how_u!")], [(0, 50, G, "cap_t"), (0.3, 50, G, "cap_catch")]],
      fx=[("prop", 0, 0.15, "box", 110, 80), ("prop", 0.15, 1, "box", 110, 80, True), ("tw", 0.2, 68, 32), ("pow", 0.6, 64, 70, "W"), ("pow", 0.75, 64, 70, "W")], sfx=[(0.15, "pop"), (0.3, "clang"), (0.6, "ting"), (0.75, "ting")]),
 dict(bg="bg_lab", a=[[(0, 30, G, "cap_stand"), (0.15, 30, G, "cap_wind"), (0.2, 30, G, "cap_throw"), (0.75, 30, G, "cap_catch")], [(0, 140, G, "how_s!"), (0.5, 140, G, "how_u!")]],
      fx=[("proj", 0.2, 0.47, 62, 60, 170, 50, "shield_spin", 20), ("proj", 0.47, 0.75, 170, 50, 52, 36, "shield_spin", 24), ("pow", 0.47, 176, 54, "W"), ("tw", 0.76, 50, 32)], sfx=[(0.47, "ting"), (0.75, "clang")]),
 dict(bg="bg_base", a=[[(0, 0, G, "bky_t"), (0.5, 0, G, "bky_u")], [(0, 40, G, "cap_block"), (0.3, 40, G, "cap_wind"), (0.35, 40, G, "cap_throw"), (0.8, 40, G, "cap_catch")],
                       [(0, 112, G, "soldier_shoot!"), (0.15, 112, G, "soldier_stand!"), (0.45, 112, G, "tum:soldier_dizzy"), (0.6, 118, G, "soldier_dizzy!")],
                       [(0, 148, G, "soldier_stand!"), (0.55, 148, G, "tum:soldier_dizzy"), (0.7, 150, G, "soldier_dizzy!")]],
      fx=[("proj", 0.05, 0.2, 110, 74, 70, 72, "ray", 0), ("pow", 0.2, 68, 72, "c"), ("proj", 0.35, 0.45, 72, 66, 120, 66, "shield_spin", 0), ("proj", 0.45, 0.55, 120, 66, 156, 66, "shield_spin", 8),
          ("proj", 0.55, 0.8, 156, 66, 60, 42, "shield_spin", 18), ("pow", 0.45, 128, 70), ("pow", 0.55, 162, 70), ("stars", 0.62, 1, 134, 52), ("stars", 0.72, 1, 166, 52)],
      sfx=[(0.05, "pew"), (0.2, "ting"), (0.45, "bonk"), (0.55, "bonk"), (0.8, "clang")]),
 # 13장면 기차
 dict(bg="bg_train", a=[[(0, 10, 14, "run:cap"), (0.5, 100, 14, "run:cap"), (0.55, 100, 14, "cap_block")], [(0, -10, 14, "walk:bky"), (0.5, 60, 14, "walk:bky"), (0.55, 60, 14, "bky_t")], [(0, 140, 14, "spy_s!"), (0.55, 140, 14, "tum:soldier_dizzy"), (0.7, 142, 14, "spy_s!")]],
      fx=[("snow",), ("pow", 0.55, 136, 36), ("stars", 0.65, 1, 156, 18)], sfx=[(0.55, "bonk")]),
 dict(bg="bg_train", a=[[(0, 60, 14, "bky_t"), (0.2, 40, 30, "bky_s"), (0.4, 30, 70, None)], [(0, 100, 14, "cap_block"), (0.3, 80, 14, "cap_t!"), (0.7, 80, 14, "cap_s!")]],
      fx=[("snow",), ("prop", 0.75, 1, "heart", 96, 30, 0.4)], sfx=[]),
 dict(bg="bg_train", a=[[(0, 80, 14, "cap_s"), (0.4, 80, 14, "cap_hero")]], fx=[("snow",), ("tw", 0.45, 96, 8)], sfx=[(0.45, "ting")]),
 # 14장면 마지막 싸움
 dict(bg="bg_airfield", a=[[(0, 20, 34, "walk:skl"), (0.4, 70, 34, "walk:skl"), (0.45, 70, 34, None)]], fx=[("prop", 0, 1, "plane", 60, 40, True)], sfx=[]),
 dict(bg="bg_sky", a=[[(0, 60, 70, "cap_t"), (0.45, 60, 38, "cap_t"), (0.5, 70, 18, "cap_hero")]], fx=[("clouds",), ("prop", 0, 1, "plane", 30, 40, True), ("pow", 0.5, 90, 40, "W")], sfx=[(0.5, "pop")]),
 dict(bg="bg_bomber", a=[[(0, 40, G, "cap_block"), (0.4, 40, G, "cap_stand")], [(0, 110, G, "skull_hold!"), (0.35, 110, G, "skull_laugh!")]],
      fx=[("proj", 0, 0.15, 108, 70, 72, 70, "ray", 0), ("pow", 0.15, 70, 70, "c"), ("glow", 0.5, 1, 122, 60, 6, 30, "c")], sfx=[(0.0, "pew"), (0.15, "ting"), (0.5, "power")]),
 dict(bg="bg_bomber", a=[[(0, 40, G, "cap_block")], [(0, 110, G, "skull_laugh!"), (0.4, 110, G, None)]],
      fx=[("glow", 0, 0.5, 122, 60, 30, 4, "c"), ("tw", 0.42, 130, 60), ("tw", 0.45, 110, 50), ("proj", 0.55, 0.85, 122, 70, 122, 96, "cube", 0), ("prop", 0.85, 1, "hole", 122, 97)], sfx=[(0.45, "pop"), (0.85, "bonk")]),
 # 15장면 얼음 바다
 dict(bg="bg_sky", a=[], fx=[("clouds",), ("prop", 0, 1, "city_far", 150, 96), ("prop", 0, 1, "plane", 20, 30)], sfx=[]),
 dict(bg="bg_radio", a=[[(0, 22, G, "cap_s"), (0.2, 22, G, "cap_t")], [(0, 128, G, "peg_s!"), (0.55, 128, G, "peg_t!")]], fx=[("glow", 0.25, 1, 96, 40, 4, 30, "c")], sfx=[]),
 dict(bg="bg_icesea", a=[], fx=[("snow",), ("prop", 0, 0.85, "plane", 10, 20), ("prop", 0.85, 1, "plane", 120, 64), ("pow", 0.85, 150, 76, "W")], sfx=[(0.85, "bonk")]),
 # 16장면 70년 뒤
 dict(bg="bg_icesea", a=[[(0, 68, 34, "lie:cap_sleep")], [(0.6, -46, 26, "walk:off"), (0.85, 4, 26, "off_t")]], fx=[("prop", 0, 1, "icebox", 52, 50), ("prop", 0, 0.6, "count", 76, 10), ("prop", 0, 1, "ice_over", 52, 50), ("snow",)], sfx=[(0.85, "pop")]),
 dict(bg="bg_modern", a=[[(0, 80, G, "cap_s"), (0.3, 80, G, "cap_s!"), (0.55, 80, G, "cap_s")]], fx=[("prop", 0, 1, "billboards", 0, 0), ("prop", 0.1, 0.9, "car", 0, 88), ("bubble", 0.15, 0.5, 96, 30, "!")], sfx=[(0.15, "pop")]),
 dict(bg="bg_modern", a=[[(0, 40, G, "cap_s")], [(0.3, 192 - 50, G, "walk:fury!"), (0.8, 110, G, "walk:fury!"), (0.85, 110, G, "fury_s!")]], fx=[("prop", 0, 1, "billboards", 0, 0)], sfx=[]),
 dict(bg="bg_modern", a=[[(0, 110, G, "fury_t!"), (0.5, 110, G, "fury_s!"), (0.75, 110, G, "fury_u!")], [(0, 40, G, "cap_s"), (0.5, 40, G, "cap_t")]],
      fx=[("prop", 0, 1, "billboards", 0, 0), ("tw", 0.8, 120, 20), ("tw", 0.85, 140, 14), ("tw", 0.9, 160, 20)], sfx=[(0.8, "ting")]),
 # 17장면 과학 한 스푼
 dict(bg="bg_science", a=[[(0, 60, 40, "lie:cap_sleep")]], fx=[("text", 0, 1, 64, 13, "SCIENCE", "f"), ("bubble", 0.6, 1, 120, 50, "?")], sfx=[(0.6, "pop")]),
 dict(bg="bg_micro", a=[], fx=[("prop", 0, 1, "cells", 0, 0), ("prop", 0.3, 1, "crystals", 0, 0)], sfx=[]),
 dict(bg="bg_micro", a=[], fx=[("prop", 0, 1, "cells", 0, 0, 1.0), ("prop", 0, 1, "crystals", 0, 0, 1.4)], sfx=[(0.3, "pop")]),
 dict(bg="bg_winter", a=[[(0, 20, 46, "bky_s"), (0.3, 20, 46, "bky_u")], [(0, 130, 46, "peg_s!"), (0.35, 130, 46, "peg_u!")]], fx=[("snow",), ("prop", 0.3, 1, "hats", 20, 130), ("bubble", 0.75, 1, 80, 30, "!")], sfx=[(0.3, "pop")]),
 dict(bg="bg_frog", a=[[(0, 86, 62, "frog"), (0.4, 86, 62, "frog_ice")]], fx=[("snow",), ("prop", 0.35, 1, "frogice", 86, 62), ("prop", 0, 0.6, "heart", 120, 40, 0.5)], sfx=[]),
 dict(bg="bg_spring", a=[[(0, 86, 62, "frog_ice"), (0.4, 86, 62, "frog"), (0.5, 86, 62, "frog_jump"), (0.75, 126, 62, "frog")]], fx=[("prop", 0, 1, "sun", 160, 80), ("pow", 0.75, 136, 76, "y"), ("prop", 0.85, 1, "sugar", 70, 20)], sfx=[(0.5, "boing"), (0.75, "pop")]),
 dict(bg="bg_micro", a=[], fx=[("prop", 0, 1, "cells", 0, 0, 0, 1), ("prop", 0, 1, "crystals", 0, 0, 0.6, 1)], sfx=[(0.2, "pop")]),
 dict(bg="bg_lab", a=[[(0, 192 - 50, G, "walk:how!"), (0.4, 110, G, "walk:how!"), (0.45, 110, G, "how_t!"), (0.7, 110, G, "how_u!")]], fx=[("prop", 0, 1, "cooler", 60, 70), ("tw", 0.7, 76, 64)], sfx=[(0.7, "ting")]),
 # 18장면 다음 편 예고
 dict(bg="bg_next", a=[], fx=[("prop", 0.15, 1, "sil", 20, 50, "r", "y"), ("prop", 0.45, 1, "sil", 70, 50, "b"), ("prop", 0.75, 1, "sil", 120, 50, "g")], sfx=[(0.15, "pop"), (0.45, "pop"), (0.75, "pop")]),
 dict(bg="bg_next", a=[[(0.25, 120, G, "cap_stand!"), (0.3, 120, G, "cap_throw!"), (0.75, 120, G, "cap_catch!")]],
      fx=[("prop", 0, 1, "sil", 10, 50, "r", "y"), ("prop", 0, 1, "sil", 40, 50, "g"), ("prop", 0.1, 1, "sil", 70, 50, "e", "f"), ("proj", 0.3, 0.75, 110, 64, 120, 40, "shield_spin", 30), ("tw", 0.78, 130, 38)],
      sfx=[(0.1, "pop"), (0.75, "clang")]),
]

# ---------------------------------------------------------------- V2.2: 길게 끌던 4곳만 컷으로 프레이밍을 바꾼다 (카메라 이동 아님, 컷 안에서는 고정)
# 컷 번호 → [(바뀌는 문장의 첫머리 또는 None(컷 시작), 배율, 중심 x, 중심 y)]. 배율 1 = 와이드, 1.6~2.4 = 미디엄·반응샷·인서트
FRAMES = {
    8:  [(None, 1.6, 104, 62)],                                              # 버키 등장 미디엄
    9:  [(None, 1.0, 96, 54), ("스티브도 친구처럼", 1.8, 66, 62)],            # 와이드 → 스티브 반응 미디엄
    12: [(None, 1.0, 96, 54), ("박사는 스티브에게", 1.8, 128, 60)],            # 와이드 → 박사 미디엄
    13: [(None, 1.8, 128, 60), ("스티브는 이렇게", 1.8, 74, 62)],              # 박사 질문 → 스티브 대답
    14: [(None, 1.4, 100, 62), ("박사는 고개를", 2.0, 128, 58)],               # 둘 → 끄덕이는 박사
    29: [(None, 1.0, 96, 54), ("이름하여", 1.8, 98, 44)],                     # 무대 와이드 → 캡틴 미디엄
    30: [(None, 1.6, 98, 46), ("속으로는", 2.2, 98, 40)],                     # 춤 미디엄 → 답답한 얼굴
    43: [(None, 1.0, 96, 54), ("하워드 스타크는", 1.8, 146, 62)],              # 와이드 → 상자를 든 하워드
    44: [(None, 2.4, 120, 82), ("이 방패는", 1.5, 96, 62)],                    # 방패 인서트 → 두 사람 미디엄
}
def framing(ci, T):
    if not V22 or ci not in FRAMES: return None
    c = CUTS[ci]; cur = None
    for word, z, cx, cy in FRAMES[ci]:
        at = c["a"] if word is None else next(x[1] for x in c["s"] if x[3].startswith(word))
        if T + 1e-6 >= at: cur = (z, cx, cy)
    return cur
def frame_big(T, size=(W, H)):
    small = frame_small(T)
    ci = max(i for i, c in enumerate(CUTS) if c["a"] <= T + 1e-6); fr = framing(ci, T)
    if fr and fr[0] != 1.0:
        z, cx, cy = fr; w, h = 192 / z, 108 / z
        x0 = min(max(cx - w / 2, 0), 192 - w); y0 = min(max(cy - h / 2, 0), 108 - h)
        small = small.crop((round(x0), round(y0), round(x0 + w), round(y0 + h)))
    return small.resize(size, Image.NEAREST)

# ---------------------------------------------------------------- 그리기
_bg = {}
AMB = {"bg_title": "stars", "bg_night": "stars", "bg_sky": "stars", "bg_micro": "stars", "bg_next": "stars", "bg_science": "stars",
       "bg_city": "city", "bg_street": "city", "bg_modern": "city", "bg_lab": "lab", "bg_base": "lab", "bg_cells": "lab", "bg_bomber": "lab",
       "bg_office": "dust", "bg_cinema": "dust", "bg_stage": "dust", "bg_tent": "dust", "bg_radio": "lab", "bg_airfield": "stars",
       "bg_field": "day", "bg_spring": "day", "bg_train": "snow", "bg_icesea": "snow", "bg_winter": "snow", "bg_frog": "snow"}
def ambient(cv, d, bg, T):
    """V2.1: 배경이 늘 조금씩 살아 있게 (별 반짝임·먼지·불빛·새·구름·눈)."""
    kind = AMB.get(bg, "dust")
    if kind in ("stars",):
        for j in range(30):
            x, y = (j * 53 + 11) % 192, (j * 29 + 5) % 70
            if (int(T * 3 + j * 1.7)) % 4 == 0: twinkle(d, x, y, "w" if j % 2 else "f")
            else: d.point((x, y), fill=C("e"))
        for j in range(3):                                   # 높이 흘러가는 구름 띠
            x = ((j * 80 + T * 6) % 260) - 40; d.ellipse((x, 6 + j * 7, x + 34, 12 + j * 7), fill=C("K"))
    if kind in ("city", "day"):
        for j in range(4):                                   # 날아가는 새
            x = ((j * 61 + T * (14 + j * 3)) % 230) - 20; y = 10 + j * 6 + round(math.sin(T * 3 + j) * 2); w = 2 if int(T * 6 + j) % 2 else 1
            d.line((x - 3, y - w, x, y), fill=C("k")); d.line((x, y, x + 3, y - w), fill=C("k"))
        for j in range(3):
            x = ((j * 90 + T * 4) % 280) - 50; d.ellipse((x, 4 + j * 5, x + 40, 12 + j * 5), fill=C("w" if kind == "day" else "K"))
    if kind in ("lab", "dust", "city"):
        for j in range(26):                                  # 떠다니는 먼지·불티
            x = (j * 37 + math.sin(T * 0.7 + j) * 6) % 192; y = (j * 23 - T * (4 + j % 4)) % 96
            d.rectangle((x, y, x + 1, y + 1), fill=C("V" if kind == "lab" else "W"))
    if kind == "lab":
        for j in range(8): d.rectangle((6 + j * 23, 22, 11 + j * 23, 25), fill=C("g" if (int(T * 2) + j) % 3 else "r"))
    if kind == "snow":
        for j in range(50): d.rectangle(((j * 37 + T * (5 + j % 4) * 4) % 192, (j * 23 + T * 20) % 108, (j * 37 + T * (5 + j % 4) * 4) % 192 + (j % 2), (j * 23 + T * 20) % 108), fill=C("w"))
    if kind == "day":
        for j in range(16):
            x = (j * 41 + T * 8) % 192; y = 80 + (j * 7) % 14; d.point((x, y + round(math.sin(T * 4 + j))), fill=C("G"))

def frame_small(T):
    ci = max(i for i, c in enumerate(CUTS) if c["a"] <= T + 1e-6); c = CUTS[ci]; sp = SPECS[ci]
    k = (T - c["a"]) / (c["b"] - c["a"])
    if sp["bg"] not in _bg: _bg[sp["bg"]] = img(sp["bg"])
    cv = _bg[sp["bg"]].copy(); d = ImageDraw.Draw(cv)
    if V21: ambient(cv, d, sp["bg"], T)
    for e in sp["fx"]:
        if e[0] in ("prop",) or e[0] in ("clouds",): fx(cv, d, T, k, e, c["a"], c["b"])
    for keys in sp["a"]: actor(cv, T, k, keys)
    for e in sp["fx"]:
        if e[0] not in ("prop", "clouds"): fx(cv, d, T, k, e, c["a"], c["b"])
    return cv

def main():
    assert len(SPECS) == len(CUTS), (len(SPECS), len(CUTS))
    if "--list" in sys.argv:
        for i, c in enumerate(CUTS): print(i, round(c["a"], 2), round(c["b"] - c["a"], 2), SPECS[i]["bg"], " | ".join(s[3][:24] for s in c["s"]))
        return
    if "--measure" in sys.argv:                            # 영상 없이 같은 잣대로 미리 재기 (4fps, 480x270)
        prev = None; still = []; ch = []
        for i in range(int(DUR * 4)):
            T = i / 4; a = np.asarray(frame_big(T, (1920, 1080)).resize((480, 270), Image.BOX).convert("RGB")).astype(int)
            if prev is not None: ch.append((np.abs(a - prev).max(axis=2) > 10).mean())
            prev = a
        ch = np.array(ch); low = ch < 0.004; runs = []; st = None
        for i, v in enumerate(low):
            if v and st is None: st = i
            if (not v or i == len(low) - 1) and st is not None: runs.append(((st + 1) / 4, (i - st + (1 if v else 0)) / 4)); st = None
        long_ = [r for r in runs if r[1] >= 2]; win = np.convolve(ch, np.ones(20) / 20, "valid")
        print("still>=2s:", len(long_), "total still s:", round(low.sum() / 4, 1), "5s windows <0.002:", int((win < 0.002).sum()), "worst:", sorted(long_, key=lambda r: -r[1])[:5])
        return
    if "--frames" in sys.argv:
        od = os.environ.get("OUTDIR", "."); ts = [float(x) for x in sys.argv[sys.argv.index("--frames") + 1:]]
        for t in ts: frame_big(t).convert("RGB").save(os.path.join(od, f"v2_{t}.png"))
        return
    # 자막·라벨: 1·2편 긴 영상과 같은 모양 (make_short 의 long 레이아웃)
    L = make_short.LAYOUTS["long"]
    make_short.W, make_short.H, make_short.SUB_SIZE, make_short.SUB_BOX = L["W"], L["H"], L["SUB_SIZE"], L["SUB_BOX"]
    tmpd = tempfile.mkdtemp(prefix="long03v2_")
    head = os.path.join(tmpd, "head.png"); make_short.header_png({"layout": "long", "footer": "엉뚱한 동화극장 · 마블 예습 3편 캡틴 아메리카"}, head)
    HEAD = Image.open(head).convert("RGBA"); SUBS = {}
    for i, s in enumerate(S):
        p = os.path.join(tmpd, f"s{i}.png"); make_short.subtitle_png(s[3], p); SUBS[i] = Image.open(p).convert("RGBA")
    # 소리
    def load(path, extra=()):
        tmp = tempfile.mktemp(suffix=".wav")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *extra, "-i", path, "-ac", "1", "-ar", str(SR), "-t", f"{DUR:.3f}", tmp], check=True)
        with wave.open(tmp) as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        os.remove(tmp); return a
    vw = [os.path.join(REC, f) for f in os.listdir(REC) if f.endswith(".wav")][0]
    voice = load(vw); n = len(voice)
    bgm = load(A.BGM, ("-stream_loop", "-1")); bgm = np.pad(bgm, (0, max(0, n - len(bgm))))[:n]
    sfx = np.zeros(n)
    for c, sp in zip(CUTS, SPECS):
        for t, kind in sp["sfx"]:
            fn, g = A.SFX[kind]; s = fn() * g; i = int((c["a"] + t * (c["b"] - c["a"])) * SR); sfx[i:i + len(s)] += s[: n - i]
    blk = SR // 100; nb = n // blk
    rms = np.sqrt(np.mean(voice[: nb * blk].reshape(nb, blk) ** 2, axis=1)); on = rms > 0.012
    gg = np.ones(nb); cur = 1.0
    for i in range(nb):
        tgt = 10 ** (-12 / 20) if on[i] else 1.0; cur += (tgt - cur) * (0.5 if tgt < cur else 0.04); gg[i] = cur
    gain = np.interp(np.arange(n), np.arange(nb) * blk + blk / 2, gg)
    out = voice / np.max(np.abs(voice)) * 0.9 + (bgm * 0.22 + sfx * 0.5) * gain * 0.5
    out = np.tanh(out * 1.05) / np.tanh(1.05); out *= 10 ** (-1.8 / 20) / np.max(np.abs(out))
    mix = os.path.join(tmpd, "mix.wav")
    with wave.open(mix, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
    # 그림
    video = os.path.join(tmpd, "video.mp4"); nf = int(math.ceil(DUR * FPS))
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", video], stdin=subprocess.PIPE)
    for fi in range(nf):
        T = fi / FPS
        big = frame_big(T)
        big.alpha_composite(HEAD)
        for i, s in enumerate(S):
            if s[1] <= T < s[2]: big.alpha_composite(SUBS[i], (0, make_short.LAYOUTS["long"]["SUB_Y"] - 150)); break
        p.stdin.write(big.convert("RGB").tobytes())
        if fi % 1800 == 0: print("frame", fi, "/", nf, flush=True)
    p.stdin.close(); p.wait()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-i", mix, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", "-t", f"{DUR:.3f}", OUT], check=True)
    json.dump([[round(c["a"], 2), round(c["b"], 2), sp["bg"]] for c, sp in zip(CUTS, SPECS)], open(os.path.join(REC, "long03_v2_cuts.json"), "w"))
    print(OUT)

if __name__ == "__main__":
    main()
