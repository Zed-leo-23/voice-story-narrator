"""마블 예습 2편 엑스맨 2 — 30초 완결형 인스타 릴스 v2 + 영어 자막 병기 (진 그레이 판. 2026-12-10 나이트크롤러 판은 short_02_nightcrawler.py) (1080x1920, 새 녹음 없음).
1편 릴스(short_01_v2)와 같은 형식: 시리즈 태그 없음 · 로고 아래 2줄 한국어 훅 + 작은 영문 훅 1줄 · 대사마다 한국어 자막 + 그 아래 작은 영어 자막.
릴리스 story-marvel-02 의 full_story.wav 에서 대사 6문장만 골라, 실제 무음 경계에서 잘라 0.1초 간격으로 이어 붙인다.
컷 경계는 모두 full_story.wav 실측 발화 시각(무음 경계)이다. 자막 글자 = 그 구간에서 실제로 들리는 말.
※ timeline.json 은 scene 14 를 한 줄(436.58~490.89)로만 갖고 있어 문장별 시각이 없다. 그래서 컷 시각은 추정하지 말고
   full_story.wav 를 faster-whisper(small, word_timestamps) + silencedetect 로 다시 재서 넣을 것 (2026-12-10 재측정).
   각 컷은 발화 뒤 실제 무음(0.3~0.9초)까지 포함해 컷 리듬을 만든다. 다음 문장이 시작되기 전에서 끊을 것.
  0.0~5.3초  : 그때, 진 그레이가 조용히 비행기 밖으로 걸어 나갔어.        — 훅 (엔진이 꺼진 제트기, 물이 밀려옴)   [src 452.60~458.05]
  5.4~7.0초  : 진은 두 손을 뻗어서,                                  — 물벽이 밀려오는 순간          [src 458.62~460.24]
  7.1~10.6초 : 밀려오는 물을 마음의 힘으로 막아 냈어.                 — 클라이맥스                    [src 460.28~463.78]
  10.7~16.2초: 그리고 동시에 친구들이 탄 비행기를 하늘로 둥실 띄워 올렸지. — 비행기가 떠오름            [src 463.72~469.30]
  16.3~21.7초: 그리고 진은 물결 속으로 사라졌어. 친구들을 지키기 위해서 말이야. — 물속으로             [src 475.80~481.30]
  21.8~28.4초: 하지만 호수 깊은 곳에서는 불타는 새 모양의 빛이 반짝, 하고 빛났대. — 불사조 (마무리) [src 481.62~488.05]
긴 영상 유도 문구·엔딩 카드 없음. 끝은 1.35초 여운. 컷 전환 효과음 없음. 고정 카메라, 유혈 없음.
그림은 1편 쇼츠와 같은 풀바디 픽셀 몸 틀 (xmen02_short.px.js + 1편 wlv/rgl), 2편 본편과 같은 색.
    node animation/marvel/px_build_08.js animation/marvel/xmen2.px.js
    node animation/marvel/px_build_08.js animation/marvel/xmen02_short.px.js
    python3 animation/marvel/short_02_v2.py [--plan] [--safe] [--frames 1 7 20] [--sheet34] [--procs 4]
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cutengine as E
from cutengine import L3
import long_08                              # 앞 편 소품·배경 움직임·글자 테두리
from long_05 import S, resolve, G

C, lerp, ease = L3.C, L3.lerp, L3.ease

# ---------------------------------------------------------------- 2편 릴스 소품 (정지 단계로만 그림, 플래시 없음)
JET = L3.img("xjet")
def P_jet02(cv, d, x, y, u, T, lift=0.0, smoke=1, scale=1.16, flip=0):
    """엑스맨 제트기. lift>0 이면 컷 진행에 따라 조금씩 떠오르고, smoke 면 엔진에서 연기가 피어오른다."""
    im = JET.resize((round(JET.width * scale), round(JET.height * scale)), Image.NEAREST)
    if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    yy = y - lift * min(1.0, u * 1.1) + (round(math.sin(T * 2.2) * 1.2) if lift > 0.5 else 0)
    if lift <= 0.5: d.ellipse((x + 10, y + round(im.height * 0.86), x + im.width - 8, y + round(im.height * 0.86) + 5), fill=C("K"))   # 바닥 그림자 (서 있을 때만)
    cv.alpha_composite(im, (int(round(x)), int(round(yy))))
    if smoke:
        for j in range(2):
            r = 2 + j
            px = x + (im.width - 6 if flip else 4) + (j * 3 if flip else -j * 3)
            py = yy + 14 - j * 6 - ((T * 5 + j * 3) % 5)
            d.ellipse((px - r, py - r, px + r, py + r), fill=C("D" if j % 2 else "e"))
def P_wall(cv, d, x, y, u, T, edge=44, stop=0, adv=1.0):
    """왼쪽에서 밀려오는 거대한 물벽. adv 까지 오른쪽으로 밀려오고, stop 이면 그 자리에서 부르르 떨며 멈춘다."""
    e = lerp(-70, edge, min(1.0, u / max(1e-6, adv))) if not stop else edge
    e = int(round(e + (math.sin(T * 9) * 2 if stop else 0)))
    if e <= 2: return
    top = int(round(12 + (2 if stop else 3 * math.sin(T * 2.5))))     # 물벽 맨 위
    d.polygon([(0, top + 10), (e * 0.5, top), (e, top + 8), (e, 108), (0, 108)], fill=C("B"))
    for k in range(9):                                                  # 물결 줄 (가로)
        yy = top + 14 + k * 10; d.line((2, yy, max(2, e - 3), yy), fill=C("b" if k % 2 else "n"))
    for k in range(5):                                                  # 흐르는 물줄기
        yy = top + 12 + k * 18; d.line((0, yy, max(0, e - 6), yy + 5), fill=C("n"))
    d.polygon([(max(0, e - 6), top + 4), (e, top - 2), (e, 108), (max(0, e - 6), 108)], fill=C("n"))   # 물벽 앞면 (밝게)
    d.line((0, top + 10, e * 0.5, top, e, top + 5), fill=C("C"), width=3)        # 물마루 하얀 거품
    d.line((e, top + 4, e, 108), fill=C("C"), width=2)                          # 앞면 거품
    for yy in range(top + 8, 108, 5): d.point((max(0, e - 5), yy), fill=C("w"))
    for j in range(12):                                                 # 마루에서 톱는 물보라 (모양 고정, 위치만)
        px = e - 14 + ((T * 22 + j * 11) % 28); py = top + 2 + ((T * 34 + j * 7) % 26)
        if px <= e + 2: d.point((round(px), round(py)), fill=C("C" if j % 2 else "w"))
def P_burst(cv, d, x, y, u, T, r0=4, r1=10):
    """양손에서 티지는 마음의 힘: 보라 테두리 동그라미 두 개 + 반짝이 (모양 고정, 크기만)"""
    r = int(lerp(r0, r1, min(1.0, u * 1.6))) + (int(T * 7) % 2)
    d.ellipse((x - r, y - r, x + r, y + r), outline=C("V"))
    d.ellipse((x - r + 2, y - r + 2, x + r - 2, y + r - 2), outline=C("v"))
    for k in range(4):
        a = T * 2 + k * 1.6; px = x + math.cos(a) * (r + 3); py = y + math.sin(a) * (r + 3)
        d.point((round(px), round(py)), fill=C("C"))
def P_bub(cv, d, x, y, u, T, n=14):
    """물속에서 올라오는 공기방울 (모양 고정, 위치만)"""
    for j in range(n):
        px = x + ((j * 37) % 110) - 40 + math.sin(T * 2 + j) * 2
        py = 104 - ((j * 23 + T * 16) % 100)
        r = 1 + (j % 2)
        d.ellipse((px - r, py - r, px + r, py + r), outline=C("n" if j % 3 else "w"))
def P_phx02(cv, d, x, y, u, T, s0=0.3, s1=1.7):
    """물속의 불사조: 작게 반짝이다가 점점 크게 (크기만 자란다, 모양은 그대로)"""
    sc = lerp(s0, s1, min(1.0, u * 1.15))
    im = L3.img("phx_s")
    im = im.resize((max(4, round(im.width * sc)), max(3, round(im.height * sc))), Image.NEAREST)
    r = round(18 * sc) + (int(T * 6) % 2)
    d.ellipse((x - r, y - r * 0.7, x + r, y + r * 0.7), outline=C("F" if int(T * 8) % 2 else "o"))
    d.ellipse((x - r // 2, y - r // 3, x + r // 2, y + r // 3), outline=C("f"))
    cv.alpha_composite(im, (int(x - im.width / 2), int(y - im.height / 2)))
import math
for _n, _f in list(globals().items()):
    if _n.startswith("P_"): L3.PROPS[_n[2:]] = _f
L3.AMB.update({"bg_lake02": "quiet", "bg_wall02": "quiet", "bg_under02": "quiet"})

# ---------------------------------------------------------------- 대사 (원본 시작, 끝, 한국어 자막, 영어 자막) — full_story.wav 무음 경계
SEGS = [
    (452.60, 458.05, "그때, 진 그레이가 조용히 비행기 밖으로 걸어 나갔어.", "Then Jean Grey quietly walked out of the jet."),
    (458.62, 460.24, "진은 두 손을 뻗어서,", "Jean reached out with both hands,"),
    (460.28, 463.78, "밀려오는 물을 마음의 힘으로 막아 냈어.", "and held back the rushing water with her mind."),
    (463.72, 469.30, "그리고 동시에 친구들이 탄 비행기를 하늘로 둥실 띄워 올렸지.", "At the same time, she lifted the jet with her friends inside."),
    (475.80, 481.30, "그리고 진은 물결 속으로 사라졌어. 친구들을 지키기 위해서 말이야.", "Then Jean vanished into the waves, to keep her friends safe."),
    (481.62, 488.05, "하지만 호수 깊은 곳에서는 불타는 새 모양의 빛이 반짝, 하고 빛났대.", "But deep in the lake, a burning bird of light flickered."),
]
VOICE = {}

# ---------------------------------------------------------------- 그림 (컷 = 대사 한 줄, 정지 단계로 나눔)
YS = 40                        # 둔덕에 선 발 높이 (스프라이트 60px: 발 = y+50)
SPECS = [
 # 0 엔진이 꺼진 제트기 곁으로 진이 걸어 나온다 (울버린·스톰은 비행기 옆에)
 S("bg_lake02", [[(0, 90, YS, "jen_sad!"), (0.16, 80, YS, "jen_w1!"), (0.42, 68, YS, "jen_w2!"), (0.68, 56, YS, "jen_w1!"), (0.9, 46, YS, "jen_sad!")],
                [(0, 116, YS + 2, "wlv_s")], [(0, 132, YS + 2, "stm_s")]],
   [("prop", 0, 1, "jet02", 62, 34, 0, 1, 1.16, 1)],
   [(0.16, "pop"), (0.9, "ting")]),
 # 1 왼쪽에서 물벽이 밀려온다 — 진이 두 손을 앞으로 내민다
 S("bg_wall02", [[(0, 56, YS, "jen_sad!"), (0.3, 56, YS, "jen_hold!")]],
   [("prop", 0, 1, "wall", 0, 42, 52, 0, 0.05), ("tw", 0.5, 74, 58)],
   [(0.3, "power")]),
 # 2 두 손으로 물을 막아 세운다 (물벽이 그 자리에서 멈춘다)
 S("bg_wall02", [[(0, 56, YS, "jen_hold!"), (0.24, 56, YS, "jen_up!"), (0.62, 56, YS, "jen_glow!")]],
   [("prop", 0, 1, "wall", 0, 42, 52, 1, 1.0), ("glow", 0.24, 1, 52, 56, 6, 14, "V"),
    ("tw", 0.3, 74, 52), ("tw", 0.5, 60, 44), ("tw", 0.62, 56, 22)],
   [(0.24, "power"), (0.62, "ting")]),
 # 3 친구들이 탄 비행기가 하늘로 떠오른다 (진은 아래에서 두 손을 든 채)
 S("bg_wall02", [[(0, 56, YS, "jen_lift!"), (0.55, 56, YS, "jen_glow!")]],
   [("prop", 0, 1, "wall", 0, 42, 52, 1, 1.0), ("prop", 0, 1, "jet02", 66, 42, 52, 0, 1.16, 1),
    ("tw", 0.15, 76, 30), ("tw", 0.45, 120, 22), ("tw", 0.75, 96, 12)],
   [(0.1, "power"), (0.55, "ting")]),
 # 4 진이 물결 속으로 사라진다 (반짝이로 흩어지며 사라짐, 방울만 남는다)
 S("bg_under02", [[(0, 88, -16, "jen_calm"), (0.42, 88, 30, "jen_calm"), (0.5, 88, 30, "dust1:jen_calm"),
                   (0.6, 88, 30, "dust2:jen_calm"), (0.72, 88, 30, "dust3:jen_calm")]],
   [("prop", 0, 1, "bub", 96, 0, 14)],
   [(0.5, "boing")]),
 # 5 물속 깊은 곳에서 불사조의 빛이 반짝인다
 S("bg_under02", [[(0.55, 88, 30, None)]],
   [("prop", 0.05, 1, "bub", 96, 0, 10), ("prop", 0.1, 1, "phx02", 96, 42, 0.30, 1.95),
    ("tw", 0.12, 78, 30), ("tw", 0.42, 108, 26), ("tw", 0.72, 92, 18)],
   [(0.1, "ting"), (0.72, "ting")]),
]

def cuts(ep):
    out = []
    for i, (a, b, ko, en) in enumerate(SEGS):
        s = [1, a, b, ko, VOICE.get(i, "reviewer")]
        out.append({"sc": i + 1, "a": a, "b": b, "s": [s]})
    return out

EP = E.Episode(rec="marvel-02", voice="full_story.wav", out="marvel02_short_v2_jean_en_sub.mp4", layout="short", specs=SPECS,
               label="마블 예습 2편 · 엑스맨 2", cuts=cuts)
EP.sway, EP.logo, EP.rev = False, False, "2.s1"
resolve(EP)

# ---------------------------------------------------------------- 쇼츠 화면·소리 (1편 highlight 와 같은 틀)
import json, time, wave, tempfile, subprocess
import numpy as np
from PIL import Image, ImageDraw
from multiprocessing import Pool
import highlight_08 as H
from highlight_08 import W, ART_Y, ART_H, LOGO_Y, SAFE_TOP, CROP34, F
from cutengine import A
A.BGM = os.path.join(E.ROOT, "animation", "music", "pad02.wav")   # 이 장면엔 낮고 조용한 패드

FPS, SR = 30, 44100
GAP, TAIL = 0.10, 1.35
OUT = os.path.join(E.ROOT, "recordings", "marvel-02", "marvel02_short_v2_jean_en_sub.mp4")
SHEET34 = os.path.join(E.ROOT, "recordings", "marvel-02", "marvel02_short_v2_jean_en_sub_crop_3x4.png")
TITLE = [[("뜨지 않는 비행기, ", "#FFFFFF"), ("밀려오는 물길", "#7FD0FF")],
         [("진 그레이", "#FFB347"), ("는 왜 ", "#FFFFFF"), ("혼자 남았을까?", "#FF5A5A")]]
EN_HOOK = "The jet can't fly. Why did Jean Grey stay behind?"
EN_FONT, EN_HOOK_SIZE, EN_SUB_SIZE, EN_COL = "NanumGothic-ExtraBold.ttf", 36, 40, "#ECECEC"
LOGO_SCALE, LOGO_MARGIN = 0.78, 36
EP.keywords = ["진 그레이", "두 손", "마음의 힘", "하늘로", "사라졌어", "불타는 새"]

OUTS = []; t = 0.0
for a, b, ko, en in SEGS: OUTS.append((t, t + (b - a), a, b, ko, en)); t += (b - a) + GAP
DUR = round(OUTS[-1][1] + TAIL, 3)

def src_time(t):
    for i, (o0, o1, a, b, *_) in enumerate(OUTS):
        if t < o1: return a + max(0.0, t - o0), i
        if i + 1 < len(OUTS) and t < OUTS[i + 1][0]: return OUTS[i + 1][2], i + 1
    return OUTS[-1][3] - 0.02, len(OUTS) - 1

def en_line_block(text, size, maxw=W - 120, stroke=3):
    f = F(size, EN_FONT); lines = [text]
    if f.getlength(text) > maxw:
        ws = text.split(); best = None
        for k in range(1, len(ws)):
            a, b = " ".join(ws[:k]), " ".join(ws[k:]); m = max(f.getlength(a), f.getlength(b))
            if best is None or m < best[0]: best = (m, [a, b])
        lines = best[1]
    lh = size + 8; im = Image.new("RGBA", (W, lh * len(lines) + 2 * stroke + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k, ln in enumerate(lines): d.text((W / 2, stroke + 2 + k * lh), ln, font=f, fill=EN_COL, anchor="mt", stroke_width=stroke, stroke_fill="#000000")
    return im.crop(im.getbbox())

def fit_block(lines, sizes=(84, 70), maxw=W - 60, gap=12):
    out = []
    for parts, sz in zip(lines, sizes):
        f = F(sz); tw = sum(f.getlength(p) for p, _ in parts)
        if tw > maxw: sz = int(sz * maxw / tw)
        out.append((sz, parts))
    return H.text_block(out, gap=gap)

OV = {}
def ov():
    if OV: return OV
    lg = H.logo(); OV["logo"] = lg.resize((round(lg.width * LOGO_SCALE), round(lg.height * LOGO_SCALE)), Image.LANCZOS)
    OV["logo_xy"] = (W - OV["logo"].width - LOGO_MARGIN, LOGO_Y)
    OV["subs"] = [EP.short_sub(s[2]) for s in SEGS]; OV["en_subs"] = [en_line_block(s[3], EN_SUB_SIZE) for s in SEGS]
    OV["title"] = fit_block(TITLE); OV["title_y"] = LOGO_Y + OV["logo"].height + 14; OV["title_min"] = OV["title_y"]
    OV["en_hook"] = en_line_block(EN_HOOK, EN_HOOK_SIZE)
    return OV

def karaoke(im, u):
    u = min(1.0, max(0.0, u * 1.08)); al = np.asarray(im).copy()
    rows = np.where(al[..., 3].max(axis=1) > 0)[0]
    if not len(rows): return im
    lines = []; st = rows[0]
    for r0, r1 in zip(rows[:-1], rows[1:]):
        if r1 - r0 > 6: lines.append((st, r0 + 1)); st = r1
    lines.append((st, rows[-1] + 1))
    spans = [(y0, y1, *np.where(al[y0:y1, :, 3].max(axis=0) > 0)[0][[0, -1]]) for y0, y1 in lines]
    total = sum(x1 - x0 for _, _, x0, x1 in spans); done = u * total
    for y0, y1, x0, x1 in spans:
        cut = x0 + max(0, min(x1 - x0, done)); done -= (x1 - x0)
        al[y0:y1, int(cut):, :3] = (al[y0:y1, int(cut):, :3] * 0.55).astype(np.uint8)
    return Image.fromarray(al)

BOXES = {}
def frame(t):
    o = ov(); T, i = src_time(t)
    fr = Image.new("RGBA", (W, 1920), "#000000")
    art = EP.art(T, W, ART_H); a = np.asarray(art)
    top = a[0:2].reshape(-1, 3).mean(0); bot = a[-2:].reshape(-1, 3).mean(0)
    oy = 46; band = np.zeros((ART_H + 2 * oy + 40, W, 3), np.float32)
    band[:oy] = top * (np.arange(oy) / oy)[:, None, None]
    nb = band.shape[0] - oy - ART_H; band[oy + ART_H:] = bot * (1 - np.arange(nb) / nb)[:, None, None]
    b = Image.fromarray(band.astype(np.uint8)); b.paste(art, (0, oy)); fr.paste(b, (0, ART_Y - oy))
    im = karaoke(o["subs"][i], (t - OUTS[i][0]) / max(0.1, OUTS[i][1] - OUTS[i][0]))
    kk = (t - OUTS[i][0]) / 0.15
    if 0 <= kk < 1: sc = 1 + 0.12 * math.sin(math.pi * kk); im = im.resize((round(im.width * sc), round(im.height * sc)), Image.BILINEAR)
    cy = H.sub_cy(im.height); sy = round(cy - im.height / 2); fr.alpha_composite(im, (round(W / 2 - im.width / 2), sy))
    en = o["en_subs"][i]; ey = sy + im.getbbox()[3] + 14
    fr.alpha_composite(en, ((W - en.width) // 2, ey))
    fr.alpha_composite(o["logo"], o["logo_xy"])
    hy = round(max(o["title_y"] - (1 - min(1, t / 0.4)) ** 3 * 60, o["title_min"]))
    fr.alpha_composite(o["title"], (0, hy))
    eh = hy + o["title"].getbbox()[3] + 8
    fr.alpha_composite(o["en_hook"], ((W - o["en_hook"].width) // 2, eh))
    BOXES.update(logo=(LOGO_Y, LOGO_Y + o["logo"].height), title=(hy + o["title"].getbbox()[1], hy + o["title"].getbbox()[3]),
                 en_hook=(eh, eh + o["en_hook"].height), art=(ART_Y, ART_Y + ART_H), ko_sub=(sy, sy + im.height), en_sub=(ey, ey + en.height))
    return fr.convert("RGB")

def cut_sfx():
    ev = []
    for i, (o0, o1, a, b, *_) in enumerate(OUTS):
        for k, kind in EP.specs[i]["sfx"]:
            ev.append((o0 + k * (o1 - o0), kind))
    return ev

def audio(path):
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", EP.voice, "-ac", "1", "-ar", str(SR), tmp], check=True)
    with wave.open(tmp) as w: v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    os.remove(tmp); n = int(DUR * SR); voice = np.zeros(n); fd = int(0.01 * SR)
    for o0, o1, a, b, *_ in OUTS:
        seg = v[int(a * SR): int(b * SR)].copy(); seg[:fd] *= np.linspace(0, 1, fd); seg[-fd:] *= np.linspace(1, 0, fd)
        i = int(o0 * SR); voice[i:i + len(seg)] = seg[: n - i]
    voice = voice / np.max(np.abs(v)) * 0.9
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-stream_loop", "-1", "-i", A.BGM, "-ac", "1", "-ar", str(SR), "-t", f"{DUR:.3f}", tmp], check=True)
    with wave.open(tmp) as w: bgm = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    os.remove(tmp); bgm = np.pad(bgm, (0, max(0, n - len(bgm))))[:n]
    sfx = np.zeros(n)
    for t0, kind in cut_sfx():
        s = A.SFX[kind][0]() * A.SFX[kind][1] * 0.45; i = int(t0 * SR); sfx[i:i + len(s)] += s[: max(0, n - i)]
    blk = SR // 100; nbk = n // blk; on = np.sqrt(np.mean(voice[: nbk * blk].reshape(nbk, blk) ** 2, axis=1)) > 0.012
    gg = np.ones(nbk); cur = 1.0
    for k in range(nbk): tgt = 10 ** (-12 / 20) if on[k] else 1.0; cur += (tgt - cur) * (0.5 if tgt < cur else 0.04); gg[k] = cur
    gain = np.interp(np.arange(n), np.arange(nbk) * blk + blk / 2, gg)
    out = voice + (bgm * 0.22 + sfx) * gain * 0.5
    fi = int(0.05 * SR); out[:fi] *= np.linspace(0, 1, fi); fo = int(TAIL * SR); out[-fo:] *= np.linspace(1, 0, fo) ** 1.5
    out = np.tanh(out * 1.05) / np.tanh(1.05); out *= 10 ** (-2.0 / 20) / np.max(np.abs(out))
    with wave.open(path, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())

def render_chunk(args):
    f0, f1, path = args
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x1920", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", "-g", "60", path], stdin=subprocess.PIPE)
    for fi in range(f0, f1): p.stdin.write(frame(fi / FPS).tobytes())
    p.stdin.close(); p.wait(); return path

def render(procs=4):
    t0 = time.time(); n = round(DUR * FPS); tmp = tempfile.mkdtemp(); step = math.ceil(n / procs); ov()
    jobs = [(k * step, min(n, (k + 1) * step), os.path.join(tmp, f"c{k}.mp4")) for k in range(procs)]
    with Pool(procs) as pool: pool.map(render_chunk, jobs)
    lst = os.path.join(tmp, "l.txt"); open(lst, "w").write("".join(f"file '{j[2]}'\n" for j in jobs))
    vid = os.path.join(tmp, "v.mp4"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vid], check=True)
    aud = os.path.join(tmp, "a.wav"); audio(aud)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vid, "-i", aud, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                    "-movflags", "+faststart", "-t", f"{DUR:.3f}", OUT], check=True)
    return OUT, n, round(time.time() - t0, 1)

def safe_check():
    worst = {}
    for o0, o1, *_ in OUTS:
        for t in (o0 + 0.05, o0 + 0.1, (o0 + o1) / 2):
            frame(t)
            for k, (y0, y1) in BOXES.items(): w = worst.get(k, (9e9, -9e9)); worst[k] = (min(w[0], y0), max(w[1], y1))
    ok = all(CROP34[0] <= y0 and y1 <= CROP34[1] for y0, y1 in worst.values()) and worst["title"][0] >= SAFE_TOP and worst["logo"][0] >= SAFE_TOP
    return worst, ok

if __name__ == "__main__":
    a = sys.argv; od = os.environ.get("OUTDIR", ".")
    if "--plan" in a:
        for o0, o1, s0, s1, ko, en in OUTS: print(f"{o0:6.2f}~{o1:6.2f}  src {s0:.2f}~{s1:.2f}  {ko} | {en}")
        print("DUR", DUR, "gap", GAP); sys.exit()
    if "--safe" in a: print(safe_check()); sys.exit()
    if "--frames" in a:
        os.makedirs(od, exist_ok=True)
        for t in a[a.index("--frames") + 1:]: frame(float(t)).save(os.path.join(od, f"v2_{t}.png"))
        sys.exit()
    if "--sheet34" in a:
        ts = [0.5, 3.5, 7.0, 10.5, 14.0, 19.0, 23.5, DUR - 0.5]; cells = []
        for t in ts:
            f = frame(t); full = f.copy(); dd = ImageDraw.Draw(full)
            for y, col in ((CROP34[0], "#00FFFF"), (CROP34[1], "#00FFFF"), (SAFE_TOP, "#FF3B3B")): dd.line((0, y, W, y), fill=col, width=6)
            crop = f.crop((0, CROP34[0], W, CROP34[1]))
            cell = Image.new("RGB", (540 + 20 + 540, 960 + 50), "#202020"); cell.paste(full.resize((540, 960)), (0, 50)); cell.paste(crop.resize((540, 720)), (560, 50 + 120))
            ImageDraw.Draw(cell).text((10, 8), f"t={t:.1f}s  full (cyan: crop y{CROP34[0]}-{CROP34[1]}, red: y{SAFE_TOP})  |  3:4 crop", font=F(28, "NanumGothic-ExtraBold.ttf"), fill="#FFFFFF")
            cells.append(cell)
        cols = 2; rows = math.ceil(len(cells) / cols); cw, ch = cells[0].size
        sh = Image.new("RGB", (cw * cols + 20 * (cols - 1), ch * rows), "#000000")
        for k, c in enumerate(cells): sh.paste(c, ((k % cols) * (cw + 20), (k // cols) * ch))
        sh.save(SHEET34); print(SHEET34); sys.exit()
    procs = int(a[a.index("--procs") + 1]) if "--procs" in a else 4
    print(json.dumps(render(procs), ensure_ascii=False))
