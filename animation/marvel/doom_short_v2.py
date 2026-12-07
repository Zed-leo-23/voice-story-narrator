"""이벤트 쇼츠 v2 '아이언맨 vs 닥터 둠: 다른 세계의 같은 토니 스타크' (1080x1920, 56초, 내레이션 없음). v1(doom_short.py)과 같은 구성·타임라인.
v2 변경: ① 분할 칸을 y 604~1700 으로 키움(아래가 비지 않게, 낙하 거리도 길게), 자막·문구는 칸 위쪽(y 1500 안)
         ② 하강 2초 동안 정면→옆→뒤→옆→정면 단계 그림으로 실제 한 바퀴 회전, 착지 충격 링·먼지·쿵
         ③ 닥터 둠 금속 마스크(doom2_*: 사각 눈구멍·세로 홈·리벳·호흡구, 초록 망토+회색 갑옷)
         ④ 개봉일: 한국 세계 최초 개봉 2026.12.16 로 통일
세이프존: 로고·제목·자막·그림 모두 y 290~1700 중 글자는 1500 안 (유튜브 3:4 그리드 크롭 y 240~1680).
    python3 animation/marvel/doom_short_v2.py [--frames 1 25 40] [--procs 4]
"""
import os, sys, math, json, time, wave, tempfile, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from multiprocessing import Pool
import cutengine as E
from cutengine import L3, A
import long_04, long_05          # 소품(갑옷 조각·제트 불꽃·별 등)과 배경 움직임 설정

W, H, FPS, SR = 1080, 1920, 30, 44100
SAFE_TOP, SAFE_BOTTOM, CROP34 = E.SAFE_TOP, E.SAFE_BOTTOM, E.CROP34
DUR, FADE = 56.0, 1.5
OUT = os.path.join(E.ROOT, "recordings", "doom", "doom_short_v2.mp4")
L3.AMB.update({"bg_latveria": "stars", "bg_throne": "dust", "bg_redsky": "stars", "bg_greensky": "stars"})

# 레이아웃 (px)
LOGO_Y = SAFE_TOP + 8
TITLE_Y = 384
ART_Y, ART_H, HALF = 604, 1096, 540   # v2: 칸을 y 1700 까지
TH, OFF = 195, 87                     # 칸 작은 판 높이(96x195), 배경(108) 위로 늘린 하늘 높이
CAP_Y = ART_Y + 78                    # 칸 위쪽 단계 설명
SUB_CY = 840                          # 자막 중심 (칸 위쪽 하늘, y 1500 안)
RED, GRN, YEL, WHT = "#FF4A4A", "#5BE36B", "#FFE033", "#FFFFFF"
def F(size, name="BlackHanSans-Regular.ttf"): return E.F(size, name)

# ---------------------------------------------------------------- 글자 그림
def text_line(parts, size, stroke=8, width=W):
    f = F(size); tw = sum(f.getlength(p) for p, _ in parts); im = Image.new("RGBA", (width, size + 24), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = (width - tw) / 2
    for p, c in parts: d.text((x, 6), p, font=f, fill=c, stroke_width=stroke, stroke_fill="#000000"); x += f.getlength(p)
    return im
def stack(lines, gap=6, width=W):
    ims = [text_line(p, s, width=width) for s, p in lines]; out = Image.new("RGBA", (width, sum(i.height for i in ims) + gap * (len(ims) - 1)), (0, 0, 0, 0)); y = 0
    for i in ims: out.alpha_composite(i, (0, y)); y += i.height + gap
    return out
def wrap_sub(text, size=60, maxw=980):
    f = F(size); words = text.split(" "); lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if f.getlength(t) > maxw and cur: lines.append(cur); cur = w
        else: cur = t
    lines.append(cur); return lines
def subtitle(text, hi=()):
    lines = wrap_sub(text); out = []
    for ln in lines:
        parts, pos = [], 0
        marks = sorted((ln.find(k), ln.find(k) + len(k), c) for k, c in hi if k in ln)
        for a, b, c in marks:
            if a > pos: parts.append((ln[pos:a], WHT))
            parts.append((ln[a:b], c)); pos = b
        if pos < len(ln): parts.append((ln[pos:], WHT))
        out.append((60, parts))
    st = stack(out, gap=0); bb = st.getbbox() or (0, 0, W, st.height)
    box = Image.new("RGBA", st.size, (0, 0, 0, 0)); ImageDraw.Draw(box).rounded_rectangle((bb[0] - 26, 0, bb[2] + 26, st.height - 1), radius=26, fill=(0, 0, 0, 150))
    box.alpha_composite(st); return box
def chip(text, bg, fg, size=34):
    f = F(size); w = int(f.getlength(text) + 36); im = Image.new("RGBA", (w, size + 22), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, size + 21), radius=14, fill=bg, outline="#000000", width=4); d.text((w / 2, (size + 22) / 2 + 1), text, font=f, fill=fg, anchor="mm"); return im
def emoji(ch, size):
    f = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
    im = Image.new("RGBA", (136, 128), (0, 0, 0, 0)); ImageDraw.Draw(im).text((0, 0), ch, font=f, embedded_color=True)
    im = im.crop(im.getbbox()); return im.resize((round(im.width * size / im.height), size), Image.LANCZOS)

OV = {}
def ov():
    if OV: return OV
    lg = E.logo_badge(0.72); OV["logo"] = (lg, (W - lg.width - 28, LOGO_Y))
    OV["title"] = stack([(84, [("아이언맨", RED), (" vs ", WHT), ("닥터 둠", GRN)]), (60, [("다른 세계의 같은 토니 스타크?", YEL)])])
    OV["chipL"] = chip("MCU 영화", "#C0283C", WHT); OV["chipR"] = chip("가설 HYPOTHESIS", "#FFE033", "#000000")
    OV["hand"] = emoji("👉", 64)
    return OV

# ---------------------------------------------------------------- 픽셀 칸 (96x108 → 540x608)
def half_bg(bg, T, side):
    cv = L3.img(bg).copy(); d = ImageDraw.Draw(cv); L3.ambient(cv, d, bg, T)
    x0 = {"L": 0, "C": 48, "R": 96}[side]; return cv, d, x0
def big(name):
    im = L3.img(name)
    if im.size == (50, 50):
        if name not in L3._big: L3._big[name] = im.resize((60, 60), Image.NEAREST)
        return L3._big[name]
    return im
def put(cv, name, cx, foot, flip=False, sx=1.0, alpha=1.0):
    """인물 그리기: cx = 몸 가운데 x, foot = 발 y (192 판 좌표)."""
    im = big(name)
    if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    if sx != 1.0: im = im.resize((max(2, round(im.width * sx)), im.height), Image.NEAREST)
    if alpha < 1: a = np.asarray(im).copy(); a[..., 3] = (a[..., 3] * alpha).astype(np.uint8); im = Image.fromarray(a)
    cv.alpha_composite(im, (round(cx - im.width / 2), round(foot - im.height)))
FOOT = 98
def tall(cv, T=0.0):
    """192x108 그림 위에 하늘을 87줄 늘려 192x195 로 (맨 윗줄 색을 그대로 이어 칠하고 별 몇 개)."""
    row = [tuple(p) for p in np.asarray(cv.convert("RGBA"))[0]]; col = max(set(row), key=row.count)    # 맨 윗줄에서 가장 많은 색 하나로 (별·구름이 줄로 늘어나지 않게)
    out = Image.new("RGBA", (192, TH), col); out.paste(cv, (0, OFF))
    d = ImageDraw.Draw(out)
    for j in range(22):
        x, y = (j * 53 + 17) % 192, (j * 31 + 5) % (OFF - 4)
        if (int(T * 3 + j * 1.7)) % 4 == 0: L3.twinkle(d, x, y, "w" if j % 2 else "f")
        else: d.point((x, y), fill=L3.C("e"))
    return out
def panel(cv, x0, T=0.0, is_tall=False):
    t_ = cv if is_tall else tall(cv, T)
    return t_.crop((x0, 0, x0 + 96, TH)).resize((HALF, ART_H), Image.NEAREST)

def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def ease_in(x): x = min(1, max(0, x)); return x * x

# 단계(4.5초씩): (왼쪽 배경, 왼쪽 [자세 앞, 자세 뒤], 왼쪽 설명, 오른쪽 배경, 오른쪽 [..], 오른쪽 설명, 소품 L, 소품 R, 자막, 강조)
STAGES = [
    ("bg_cave", ["ton_t", "mk1_s"], "2008 | 동굴에서 마크1", "bg_starklab", ["ton_s", "ton_u"], "천재 발명가 토니",
     [("prop", 0, 0.5, "scraps", 4, 86)], [("prop", 0, 1, "tablet", 128, 40)], "둘 다 천재 발명가로 시작해!", [("천재 발명가", YEL)]),
    ("bg_nycsky", ["irn_fly", "irn_s"], "아이언맨 탄생", "bg_gamma", ["ton_s", "ton_t"], "실험 사고! (가설)",
     [("prop", 0, 0.5, "jetflame", 62, 70)], [("pow", 0.22, 126, 50, "g"), ("pow", 0.3, 120, 60, "f"), ("prop", 0.22, 0.8, "puff", 124, 46)], "한 명은 영웅의 길로…", [("영웅의 길", RED)]),
    ("bg_nyc", ["irn_s", "irn_u"], "2012 | 어벤져스", "bg_latveria", ["dmask_s", "dmask_u"], "쇠 가면을 쓰다 (가설)",
     [("text", 0, 1, 52, 14, "AVENGERS", "f")], [], "다른 한 명은 쇠 가면의 길로?", [("쇠 가면", GRN)]),
    ("bg_wakfield", ["irn_end_s", "irn_end_u"], "2019 | 엔드게임", "bg_throne", ["doom2_s", "doom2_magic"], "초록 망토의 왕 (가설)",
     [("text", 0.5, 1, 52, 14, "2019", "f")], [], "같은 머리, 다른 마음!", [("다른 마음", YEL)]),
]
T_STAGE0, STAGE_LEN = 4.5, 4.5
T_REVEAL, T_IRON = 22.5, (22.6, 24.6)       # v2: 하강 2초
T_DOOM = (26.0, 28.0)
T_CARDS, CARD_LEN = 33.0, 4.0
T_OUTRO = 49.0

def fx_at(cv, d, e, k, T, a, b):
    """L3.fx 를 단계 안 비율 k 로 (소품·글자·펑)."""
    L3.fx(cv, d, T, k, e, a, b)

def stage_half(fr, side, bg, poses, k, T, a, b, fxl):
    cv, d, _ = half_bg(bg, T, "C"); x0 = 48
    for e in fxl:
        if e[0] in ("prop",): fx_at(cv, d, e, k, T, a, b)
    base = poses[0] if k < 0.5 else poses[1]; ALT = {"ton_t": "ton_s", "ton_s": "ton_t", "ton_u": "ton_s", "mk1_s": "mk1_u", "irn_fly": "irn_fly", "irn_s": "irn_u", "irn_u": "irn_s",
        "dmask_s": "dmask_t", "dmask_u": "dmask_s", "irn_end_s": "irn_end_u", "irn_end_u": "irn_end_s", "doom2_s": "doom2_t", "doom2_magic": "doom2_u"}
    pose = base if int((T - a) / 1.1) % 2 == 0 else ALT.get(base, base)
    yfoot = FOOT
    if pose == "irn_fly": yfoot = 70
    put(cv, pose, x0 + 48, yfoot, flip=(side == "R"))
    for e in fxl:
        if e[0] not in ("prop",): fx_at(cv, d, e, k, T, a, b)
    fr.paste(panel(cv, x0, T), (0 if side == "L" else HALF, ART_Y))

SPIN = {"irn_s": ["irn_s", "irn_side", "irn_back", "irn_side!", "irn_s"], "doom2_s": ["doom2_s", "doom2_side", "doom2_back", "doom2_side!", "doom2_s"]}
def spin_drop(fr, side, bg, pose, T, t0, t1, settle):
    """위에서 아래로 2초 동안 내려오며 정면→옆→뒤→옆→정면 단계 그림으로 한 바퀴 돌고 착지 (충격 링·먼지)."""
    cv, d, _ = half_bg(bg, T, "C"); x0 = 48; tv = tall(cv, T); dv = ImageDraw.Draw(tv)
    u = (T - t0) / (t1 - t0); ground = FOOT + OFF
    if u < 0: fr.paste(panel(tv, x0, T, True), (0 if side == "L" else HALF, ART_Y)); return
    if u < 1:
        foot = 64 + (ground - 64) * u ** 1.4; seq = SPIN[pose]; nm = seq[min(len(seq) - 1, int(u * len(seq)))]   # 화면 맨 위(몸 전체가 보이는 곳)에서 출발
        fl = nm.endswith("!"); nm = nm.rstrip("!")
        put(tv, nm, x0 + 48, foot, flip=fl ^ (side == "R"))
        for j in range(3): dv.line((x0 + 40 + j * 8, foot - 70 - j * 6, x0 + 40 + j * 8, foot - 62 - j * 6 - 10), fill=L3.C("W"))   # 바람 줄
    else:
        dt = T - t1
        if dt < 0.7:                                   # 착지 충격 링 + 먼지 (그 자리에서만, 화면은 고정)
            for j in range(2):
                r = 6 + (dt + j * 0.12) * 70; dv.ellipse((x0 + 48 - r, ground - r * 0.22, x0 + 48 + r, ground + r * 0.22), outline=L3.C("w" if j == 0 else "f"))
            for j in range(12):
                ang = j * math.pi / 11; r = 8 + dt * 50; dv.rectangle((round(x0 + 48 + math.cos(ang) * r), round(ground - 2 - math.sin(ang) * r * 0.35 - dt * 10), round(x0 + 49 + math.cos(ang) * r), round(ground - 1 - math.sin(ang) * r * 0.35 - dt * 10)), fill=L3.C("W"))
        put(tv, settle(T), x0 + 48, ground, flip=(side == "R"))
    fr.paste(panel(tv, x0, T, True), (0 if side == "L" else HALF, ART_Y))

def big_text(fr, side, en, ko, col, t, t0):
    if t < t0: return
    k = min(1, (t - t0) / 0.25); sc = 0.6 + 0.4 * (1 - (1 - k) ** 3) + 0.08 * math.sin(math.pi * k)
    f = F(64); fs = min(64, int(64 * (HALF - 40) / f.getlength(en)))       # 칸 폭에 맞춰 글자 크기를 줄인다
    im = stack([(fs, [(en, col)]), (52, [(ko, WHT)])], gap=0, width=HALF)
    im = im.resize((round(im.width * sc), round(im.height * sc)), Image.BILINEAR)
    cx = HALF / 2 + (0 if side == "L" else HALF); fr.alpha_composite(im, (round(cx - im.width / 2), ART_Y + 300))

# ---------------------------------------------------------------- 비교 카드 (실제 발간 이슈만)
CARDS = [
    dict(tag=("HYPOTHESIS | MCU 가설", "#FFE033", "#000000"), title="Avengers: Doomsday (2026.12.16 개봉)",
         lines=["아이언맨 배우가 닥터 둠 역으로 돌아온다 (2024년 발표)", "둠 = 다른 세계의 토니? 공식 확인은 아직 없음!"], art=("irn_s", "?", "doom2_s")),
    dict(tag=("COMICS | 원작", "#C0283C", WHT), title="What If? Iron Man: Demon in an Armor (2010)",
         lines=["대학 실험 사고로 토니와 둠의 몸이", "서로 뒤바뀌는 '만약에' 이야기"], art=("ton_s", "<>", "doom2_s")),
    dict(tag=("COMICS | 원작", "#C0283C", WHT), title="Infamous Iron Man (2016~2017)",
         lines=["토니가 깨어나지 못하는 동안", "둠이 아이언맨이 되었다! (반대 방향)"], art=("doom2_point", "->", "irn_s")),
    dict(tag=("COMICS | 원작", "#C0283C", WHT), title="One World Under Doom (2025)",
         lines=["둠이 소서러 슈프림이 되어", "온 세계의 황제가 되는 이야기"], art=("doom2_magic", "*", None)),
]
def card(fr, i, t):
    c = CARDS[i]; t0 = T_CARDS + i * CARD_LEN; k = (t - t0) / CARD_LEN
    bg = Image.new("RGBA", (W, ART_H), "#14102a"); d = ImageDraw.Draw(bg)
    for j in range(40): d.point(((j * 211) % W, (j * 97) % ART_H), fill="#5a5080" if (int(t * 3) + j) % 4 else "#FFE033")
    pulse = int((t - t0) / 0.5) % 2                                   # 테두리 색이 천천히 번갈아 (번쩍임 아님)
    d.rounded_rectangle((24, 12, W - 24, ART_H - 12), radius=28, outline=(("#FFE033", "#FFB020") if i == 0 else ("#FF4A4A", "#C0283C"))[pulse], width=10)
    tag = chip(c["tag"][0], c["tag"][1], c["tag"][2], 36); bg.alpha_composite(tag, (52, 330))
    f = F(48); tw = f.getlength(c["title"]); fs = 48 if tw < W - 120 else int(48 * (W - 120) / tw); f = F(fs)
    d.text((W / 2, 440), c["title"], font=f, fill=WHT, anchor="mm", stroke_width=5, stroke_fill="#000000")
    for j, ln in enumerate(c["lines"]): d.text((W / 2, 520 + j * 62), ln, font=F(44), fill=YEL if j == 1 else WHT, anchor="mm", stroke_width=5, stroke_fill="#000000")
    # 픽셀 그림 (단계: 절반 지나면 자세가 바뀐다)
    small = Image.new("RGBA", (192, 60), (0, 0, 0, 0)); sd = ImageDraw.Draw(small)
    a, mid, b = c["art"]; step = k >= 0.5
    if mid == "<>" and step: a, b = b, a
    AL = {"irn_s": "irn_u", "doom2_s": "doom2_t", "ton_s": "ton_t", "doom2_point": "doom2_t", "doom2_magic": "doom2_u"}
    if int((t - t0) / 1.0) % 2: a, b = AL.get(a, a), (AL.get(b, b) if b else b)
    put(small, a, 60, 58, flip=False)
    if b: put(small, b, 132, 58, flip=True)
    mx = 96
    if mid == "?": sd.text((mx - 3, 22), "?", fill="#FFE033")
    elif mid == "<>": sd.line((84, 30, 108, 30), fill="#FFE033", width=2); sd.polygon([(84, 26), (78, 30), (84, 34)], fill="#FFE033"); sd.polygon([(108, 26), (114, 30), (108, 34)], fill="#FFE033")
    elif mid == "->": sd.line((84, 30, 106, 30), fill="#FFE033", width=2); sd.polygon([(106, 25), (113, 30), (106, 35)], fill="#FFE033")
    elif mid == "*":
        for j in range(5):
            ang = t * 1.5 + j * 2 * math.pi / 5; sd.point((round(120 + math.cos(ang) * 22), round(30 + math.sin(ang) * 12)), fill="#5BE36B")
        sd.ellipse((128, 18, 152, 42), fill="#2f5fb8", outline="#1b1630"); sd.ellipse((134, 24, 142, 32), fill="#3fae5a")
    art = small.resize((192 * 5, 60 * 5), Image.NEAREST); bg.alpha_composite(art, ((W - art.width) // 2, ART_H - art.height - 50))
    fr.alpha_composite(bg, (0, ART_Y))

# ---------------------------------------------------------------- 자막 (구간마다)
SUBS = [(0.0, 4.5, "만약 다른 세계의 토니가 닥터 둠이 됐다면?", [("닥터 둠", GRN), ("토니", RED)])]
SUBS += [(T_STAGE0 + i * STAGE_LEN, T_STAGE0 + (i + 1) * STAGE_LEN, s[8], s[9]) for i, s in enumerate(STAGES)]
SUBS += [(T_REVEAL, 27.6, "두 사람이 하늘에서 내려온다!", [("하늘", YEL)]), (27.6, T_CARDS, "같은 얼굴, 다른 이름!", [("다른 이름", YEL)])]
SUBS += [(T_CARDS, T_CARDS + CARD_LEN, "이건 아직 가설이야", [("가설", YEL)]), (T_CARDS + CARD_LEN, T_CARDS + 3 * CARD_LEN, "원작 코믹스에는 이런 이야기가 있어", [("원작 코믹스", RED)]),
         (T_CARDS + 3 * CARD_LEN, T_OUTRO, "둠은 마침내 세계의 황제까지!", [("세계의 황제", GRN)])]
SUBS += [(T_OUTRO, 52.8, "가설일까, 진짜일까? 둠스데이에서 확인하자!", [("둠스데이", GRN)]), (52.8, DUR, "다음 편: 마블 6편 엔드게임, 구독하고 기다려 줘!", [("마블 6편 엔드게임", YEL)])]
_subc = {}
def sub_img(i):
    if i not in _subc: _subc[i] = subtitle(SUBS[i][2], SUBS[i][3])
    return _subc[i]

def draw_divider(fr):
    d = ImageDraw.Draw(fr); d.rectangle((HALF - 4, ART_Y, HALF + 3, ART_Y + ART_H - 1), fill="#FFE033"); d.rectangle((HALF - 1, ART_Y, HALF, ART_Y + ART_H - 1), fill="#000000")

# ---------------------------------------------------------------- 한 프레임
def frame(t):
    o = ov(); fr = Image.new("RGBA", (W, H), "#000000")
    divider = True; caps = None
    if t < T_STAGE0:                                                     # ① 후킹: 같은 토니 둘
        for side in ("L", "R"):
            cv, d, _ = half_bg("bg_starklab", t, "C"); put(cv, "ton_s" if t < 2.2 else "ton_t", 96, FOOT, flip=(side == "R"))
            if 1.5 <= t: L3.twinkle(d, 96, 40) if int(t * 4) % 2 else None
            fr.paste(panel(cv, 48, t), (0 if side == "L" else HALF, ART_Y))
        draw_divider(fr)
        hk = stack([(76, [("같은 사람,", WHT)])] + ([(76, [("다른 선택!", YEL)])] if t >= 1.5 else []), gap=0)
        fr.alpha_composite(hk, (0, ART_Y + 400))
        caps = ("토니 스타크", "토니 스타크")
    elif t < T_REVEAL:                                                   # ② 두 갈래 과정 (단계 정지 그림)
        i = int((t - T_STAGE0) // STAGE_LEN); a = T_STAGE0 + i * STAGE_LEN; b = a + STAGE_LEN; k = (t - a) / STAGE_LEN; s = STAGES[i]
        stage_half(fr, "L", s[0], s[1], k, t, a, b, s[6]); stage_half(fr, "R", s[3], s[4], k, t, a, b, s[7]); caps = (s[2], s[5])
    elif t < T_CARDS:                                                    # 하이라이트: 회전하며 내려와 착지
        spin_drop(fr, "L", "bg_redsky", "irn_s", t, *T_IRON, lambda T: ["irn_s", "irn_u", "irn_s", "irn_t"][int(max(0, T - 25.6) / 1.1) % 4] if T > 25.6 else "irn_s")
        spin_drop(fr, "R", "bg_greensky", "doom2_s", t, *T_DOOM, lambda T: ["doom2_s", "doom2_point", "doom2_u", "doom2_t"][int(max(0, T - 29.0) / 1.1) % 4] if T > 29.0 else "doom2_s")
        draw_divider(fr)
        big_text(fr, "L", "I am Iron Man", "아임 아이언맨", RED, t, T_IRON[1] + 0.1)
        big_text(fr, "R", "I am Doctor Doom", "아임 닥터 둠", GRN, t, T_DOOM[1] + 0.1)
        caps = ("아이언맨", "닥터 둠")
    elif t < T_OUTRO:                                                    # ③ 가설 vs 원작 카드
        card(fr, min(3, int((t - T_CARDS) // CARD_LEN)), t); divider = False
    else:                                                                # ④ 마무리 훅
        for side, bg, poses in (("L", "bg_redsky", ["irn_s", "irn_u"]), ("R", "bg_greensky", ["doom2_s", "doom2_u"])):
            cv, d, _ = half_bg(bg, t, "C"); put(cv, poses[int((t - T_OUTRO) // 1.0) % 2], 96, FOOT, flip=(side == "R"))
            fr.paste(panel(cv, 48, t), (0 if side == "L" else HALF, ART_Y))
        draw_divider(fr)
        hk = stack([(66, [("정답은 ", WHT), ("둠스데이", GRN), ("에서!", WHT)]), (46, [("어벤져스: 둠스데이 | 2026.12.16", YEL)])], gap=0)
        fr.alpha_composite(hk, (0, ART_Y + 400))
        if t >= 52.8:
            pill = Image.new("RGBA", (W, 96), (0, 0, 0, 0)); pd = ImageDraw.Draw(pill); txt = "구독하고 다음 편 보기!"; f = F(48); w = o["hand"].width + 16 + f.getlength(txt); x0 = (W - w) / 2
            pd.rounded_rectangle((x0 - 28, 4, x0 + w + 28, 92), radius=44, fill="#E62117", outline=WHT, width=5); pill.alpha_composite(o["hand"], (round(x0), 48 - o["hand"].height // 2))
            pd.text((x0 + o["hand"].width + 16, 50), txt, font=f, fill=WHT, anchor="lm", stroke_width=4, stroke_fill="#5a0000"); fr.alpha_composite(pill, (0, ART_Y + 580))
        caps = ("MCU 영화", "가설")
    if divider:
        if T_STAGE0 <= t < T_REVEAL: draw_divider(fr)
        if T_STAGE0 <= t < T_REVEAL or t < T_STAGE0:
            fr.alpha_composite(o["chipL"], (16, ART_Y + 14)); fr.alpha_composite(o["chipR"], (W - o["chipR"].width - 16, ART_Y + 14))
    if caps:
        for j, cap in enumerate(caps):
            im = text_line([(cap, RED if j == 0 else GRN)], 44, stroke=6, width=HALF); fr.alpha_composite(im, (j * HALF, CAP_Y))
    for i, (a, b, _, _) in enumerate(SUBS):
        if a <= t < b:
            im = sub_img(i); kk = (t - a) / 0.15
            if kk < 1: sc = 1 + 0.1 * math.sin(math.pi * kk); im = im.resize((round(im.width * sc), round(im.height * sc)), Image.BILINEAR)
            cy = min(SUB_CY, SAFE_BOTTOM - im.height / 2 - 6); fr.alpha_composite(im, (round(W / 2 - im.width / 2), round(cy - im.height / 2))); break
    fr.alpha_composite(o["title"], (0, TITLE_Y)); fr.alpha_composite(o["logo"][0], o["logo"][1])
    if t > DUR - FADE:                                                   # 마지막 1.5초 페이드아웃
        k = (t - (DUR - FADE)) / FADE; fr.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, round(255 * min(1, k)))))
    return fr.convert("RGB")

# ---------------------------------------------------------------- 소리 (BGM + 효과음, 내레이션 없음)
def tsec(d): return np.arange(int(SR * d)) / SR
def riser(d=1.2):
    t = tsec(d); f = 180 + (1400 - 180) * (t / d) ** 2; ph = 2 * np.pi * np.cumsum(f) / SR
    n = np.random.default_rng(1).standard_normal(len(t)); n = np.convolve(n, np.ones(8) / 8, "same")
    return (np.sin(ph) * 0.5 + n * 0.25) * (t / d) ** 1.6 * 0.8
def thud():
    t = tsec(0.6); return (np.sin(2 * np.pi * 52 * t) * np.exp(-t * 7) + np.sin(2 * np.pi * 90 * t) * np.exp(-t * 14) * 0.5) * 0.95
def ring():
    t = tsec(1.4); return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * dcy) * g for f, dcy, g in ((523, 2.2, 0.5), (1312, 3.0, 0.3), (2170, 4.5, 0.2), (3011, 6, 0.1))) * 0.8
CUSTOM = {"riser": riser, "thud": thud, "ring": ring}
SFX = [(0.3, "pop"), (1.5, "ting")]
for i in range(4):
    a = T_STAGE0 + i * STAGE_LEN; SFX += [(a, "pop"), (a + STAGE_LEN / 2, "clang" if i in (0, 3) else "power" if i == 1 else "ting")]
SFX += [(T_IRON[0] - 1.2 + 0.3, "riser"), (T_IRON[1], "thud"), (T_IRON[1] + 0.02, "clang"), (T_IRON[1] + 0.12, "ting"),
        (T_DOOM[0] - 1.0, "riser"), (T_DOOM[1], "thud"), (T_DOOM[1] + 0.02, "ring"), (29.5, "pop"), (31.0, "pop")]
SFX += [(T_CARDS + i * CARD_LEN, "pop") for i in range(4)] + [(T_CARDS + i * CARD_LEN + 2, "ting") for i in range(4)]
SFX += [(T_OUTRO, "power"), (52.8, "pop")]
def mix(path):
    n = int(DUR * SR)
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-stream_loop", "-1", "-i", A.BGM, "-ac", "1", "-ar", str(SR), "-t", f"{DUR:.3f}", tmp], check=True)
    with wave.open(tmp) as w: bgm = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    os.remove(tmp); bgm = np.pad(bgm, (0, max(0, n - len(bgm))))[:n]
    fx = np.zeros(n)
    for t, kind in SFX:
        s = CUSTOM[kind]() if kind in CUSTOM else A.SFX[kind][0]() * A.SFX[kind][1]; i = int(t * SR); fx[i:i + len(s)] += s[: n - i]
    duck = np.ones(n)                                                     # 착지 순간엔 BGM 을 살짝 낮춘다
    for t, kind in SFX:
        if kind == "thud": i = int(t * SR); duck[i:i + int(0.8 * SR)] = np.minimum(duck[i:i + int(0.8 * SR)], np.linspace(0.45, 1, int(0.8 * SR))[: n - i])
    out = bgm * 0.5 * duck + fx * 0.55
    fi = int(0.3 * SR); out[:fi] *= np.linspace(0, 1, fi); fo = int(FADE * SR); out[-fo:] *= np.linspace(1, 0, fo)
    out = np.tanh(out * 1.1) / np.tanh(1.1); out *= 10 ** (-2.8 / 20) / np.max(np.abs(out))     # AAC 변환 뒤에도 최고 -1.5dB 아래
    with wave.open(path, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())

def render_chunk(args):
    f0, f1, path = args
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", "-g", "60", path], stdin=subprocess.PIPE)
    for fi in range(f0, f1): p.stdin.write(frame(fi / FPS).tobytes())
    p.stdin.close(); p.wait(); return path

def render(procs=4):
    t0 = time.time(); n = round(DUR * FPS); tmp = tempfile.mkdtemp(); step = math.ceil(n / procs); ov()
    jobs = [(k * step, min(n, (k + 1) * step), os.path.join(tmp, f"c{k}.mp4")) for k in range(procs)]
    with Pool(procs) as pool: pool.map(render_chunk, jobs)
    lst = os.path.join(tmp, "l.txt"); open(lst, "w").write("".join(f"file '{j[2]}'\n" for j in jobs))
    vid = os.path.join(tmp, "v.mp4"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vid], check=True)
    aud = os.path.join(tmp, "a.wav"); mix(aud); os.makedirs(os.path.dirname(OUT), exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vid, "-i", aud, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                    "-movflags", "+faststart", "-t", f"{DUR:.3f}", OUT], check=True)
    return OUT, n, round(time.time() - t0, 1)

if __name__ == "__main__":
    a = sys.argv; od = os.environ.get("OUTDIR", ".")
    if "--frames" in a:
        os.makedirs(od, exist_ok=True)
        for t in a[a.index("--frames") + 1:]: frame(float(t)).save(os.path.join(od, f"doomv2_{t}.png"))
        sys.exit()
    procs = int(a[a.index("--procs") + 1]) if "--procs" in a else 4
    print(json.dumps(render(procs), ensure_ascii=False))
