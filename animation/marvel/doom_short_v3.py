"""이벤트 쇼츠 v3 '아이언맨 vs 닥터 둠' (1080x1920, 58초, 내레이션 없음: BGM + 효과음 + 글자). v2(doom_short_v2.py)를 바탕으로 설정 오류를 바로잡음.
화면에서 세 층을 구분한다:
  (A) 공식 설정 OFFICIAL — 닥터 둠의 정체: 본명 빅터 폰 둠(토니와 다른 인물), 폭군을 몰아낸 라트베리아 국왕,
      실험 사고로 다친 얼굴을 철가면·철갑옷으로, 과학+마법 최강·자신을 '둠'이라 부름.
  (B) MCU 캐스팅 사실 — 로버트 다우니 주니어가 '빅터 폰 둠' 역(공식 발표). 그 위의 팬 가설(흑화한 다른 세계의 토니)은 HYPOTHESIS 로 계속 표시.
  (C) 원작 코믹스 COMICS — 실제 발간작만 (What If? Demon in an Armor 2010 / Infamous Iron Man 2016~17 / One World Under Doom 2025).
v2 장점 유지: 칸 y 604~1700, 2초 하강 한 바퀴 회전 + 착지 충격 링, 금속 둠 마스크, 개봉일 2026.12.16, 오른쪽 위 로고.
라벨 알약: 반투명 검정 + 흰 글자 + 색 테두리, 각 칸 가운데 정렬 (가운데 금색 구분선을 넘지 않음). 두 칸에 걸치는 말은 위쪽 전체 폭 자막으로만.
    python3 animation/marvel/doom_short_v3.py [--frames 2 12 31] [--procs 4]
"""
import os, sys, math, json, time, tempfile, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw
from multiprocessing import Pool
import doom_short_v2 as V
from doom_short_v2 import (W, H, FPS, HALF, ART_Y, ART_H, CAP_Y, SUB_CY, TITLE_Y, FOOT, SAFE_BOTTOM, RED, GRN, YEL, WHT, F, L3, E,
                           text_line, stack, half_bg, put, panel, stage_half, spin_drop, draw_divider, emoji)

DUR, FADE = 58.0, 1.5
V.DUR = DUR
OUT = os.path.join(E.ROOT, "recordings", "doom", "doom_short_v3.mp4")
BLU = "#4AA8FF"

# ---------------------------------------------------------------- 글자·라벨
def fit_line(parts, size, maxw, stroke=6, width=None):
    f = F(size); tw = sum(f.getlength(p) for p, _ in parts)
    if tw > maxw: size = max(26, int(size * maxw / tw))
    return text_line(parts, size, stroke=stroke, width=width or HALF)
def pill(text, border, size=32, maxw=HALF - 40):
    """라벨 알약: 반투명 검정 + 흰 글자 + 색 테두리 (어두운 배경에서도 또렷하게). '\n' 이면 두 줄."""
    if "\n" in text:
        l1, l2 = text.split("\n"); f = F(size); tw = max(f.getlength(l1), f.getlength(l2))
        if tw > maxw - 44: size = max(22, int(size * (maxw - 44) / tw)); f = F(size); tw = max(f.getlength(l1), f.getlength(l2))
        w, h = int(tw + 44), 2 * size + 30; im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, w - 1, h - 1), radius=22, fill=(0, 0, 0, 185), outline=border, width=5)
        d.text((w / 2, 13 + size / 2), l1, font=f, fill=border, anchor="mm"); d.text((w / 2, 17 + size * 1.5), l2, font=f, fill=WHT, anchor="mm"); return im
    f = F(size); tw = f.getlength(text)
    if tw > maxw - 44: size = max(22, int(size * (maxw - 44) / tw)); f = F(size); tw = f.getlength(text)
    w, h = int(tw + 44), size + 24; im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=h // 2, fill=(0, 0, 0, 185), outline=border, width=5)
    d.text((w / 2, h / 2 + 1), text, font=f, fill=WHT, anchor="mm"); return im
def put_pill(fr, im, side, y):
    x0 = 0 if side == "L" else HALF; fr.alpha_composite(im, (round(x0 + (HALF - im.width) / 2), y))   # 각 칸 가운데
def subtitle(text, hi=()):
    lines = []
    for raw in text.split("\n"): lines += V.wrap_sub(raw)
    out = []
    for ln in lines:
        parts, pos = [], 0
        marks = sorted((ln.find(k), ln.find(k) + len(k), c) for k, c in hi if k in ln)
        for a, b, c in marks:
            if a >= pos:
                if a > pos: parts.append((ln[pos:a], WHT))
                parts.append((ln[a:b], c)); pos = b
        if pos < len(ln): parts.append((ln[pos:], WHT))
        out.append((60, parts))
    st = stack(out, gap=0); bb = st.getbbox() or (0, 0, W, st.height)
    box = Image.new("RGBA", st.size, (0, 0, 0, 0)); ImageDraw.Draw(box).rounded_rectangle((bb[0] - 26, 0, bb[2] + 26, st.height - 1), radius=26, fill=(0, 0, 0, 160))
    box.alpha_composite(st); return box

# 작은 픽셀 아이콘 (12x12 → 크게): 가면·왕관·불꽃·책
def icon(kind, size=56):
    im = Image.new("RGBA", (12, 12), (0, 0, 0, 0)); d = ImageDraw.Draw(im); k = "#1b1630"
    if kind == "mask":
        d.rounded_rectangle((1, 0, 10, 11), 2, fill="#c9c3dc", outline=k); d.rectangle((3, 4, 4, 5), fill=k); d.rectangle((7, 4, 8, 5), fill=k); d.line((5, 1, 5, 3), fill="#7a7a8a")
        d.rectangle((4, 8, 7, 9), fill="#7a7a8a"); d.point((2, 1), fill="#3a3350"); d.point((9, 1), fill="#3a3350")
    elif kind == "crown":
        d.polygon([(1, 9), (1, 3), (3, 6), (6, 2), (9, 6), (11, 3), (11, 9)], fill="#f4c430", outline=k); d.rectangle((1, 9, 11, 11), fill="#c8901c", outline=k); d.point((6, 5), fill="#e23a3a")
    elif kind == "fire":
        d.polygon([(6, 0), (10, 6), (9, 10), (6, 11), (3, 10), (2, 6)], fill="#ff7b2e", outline=k); d.polygon([(6, 4), (8, 8), (6, 10), (4, 8)], fill="#ffcf4a")
    elif kind == "book":
        d.rectangle((1, 2, 10, 11), fill="#8c5ad8", outline=k); d.line((3, 2, 3, 11), fill=k); d.point((7, 5), fill="#7CFC4A"); d.point((6, 6), fill="#7CFC4A"); d.point((8, 6), fill="#7CFC4A"); d.point((7, 7), fill="#7CFC4A")
    return im.resize((size, size), Image.NEAREST)

FACTS = [  # (나오는 시각, 아이콘, 글자)  — 공식 설정 (A)
    (4.6, "mask", [("본명 ", WHT), ("빅터 폰 둠", GRN)]),
    (7.0, "crown", [("라트베리아 ", WHT), ("국왕", YEL)]),
    (9.5, "fire", [("사고 화상, ", WHT), ("철가면", "#C9C3DC")]),
    (12.0, "book", [("과학", YEL), ("+", WHT), ("마법", GRN), (" 최강", WHT)]),
]
def facts(fr, t):
    shown = [f for f in FACTS if t >= f[0]]
    if not shown: return
    x0, y0, rh = HALF + 14, ART_Y + 296, 86
    box = Image.new("RGBA", (HALF - 28, rh * len(FACTS) + 20), (0, 0, 0, 0)); ImageDraw.Draw(box).rounded_rectangle((0, 0, box.width - 1, 10 + rh * len(shown) + 8), radius=22, fill=(0, 0, 0, 150), outline="#5BE36B", width=4)
    fr.alpha_composite(box, (x0, y0))
    for j, (t0, kind, parts) in enumerate(shown):
        pop = min(1, (t - t0) / 0.2); y = y0 + 12 + j * rh
        ic = icon(kind, 64); fr.alpha_composite(ic, (x0 + 14, y + 4))
        ln = fit_line(parts, 44, HALF - 28 - 110, stroke=6, width=HALF - 28 - 92)
        if pop < 1: a = np.asarray(ln).copy(); a[..., 3] = (a[..., 3] * pop).astype(np.uint8); ln = Image.fromarray(a)
        fr.alpha_composite(ln, (x0 + 88, y + 4))

def big_text(fr, side, en, ko, col, t, t0):
    """'I am …' 큰 글자: 칸 폭보다 좁게(구분선에 닿지 않게), 2줄 자막 아래에."""
    if t < t0: return
    k = min(1, (t - t0) / 0.25); sc = 0.6 + 0.4 * (1 - (1 - k) ** 3) + 0.06 * math.sin(math.pi * k)
    f = F(62); fs = min(62, int(62 * (HALF - 110) / f.getlength(en)))
    im = stack([(fs, [(en, col)]), (50, [(ko, WHT)])], gap=0, width=HALF); im = im.resize((round(im.width * sc), round(im.height * sc)), Image.BILINEAR)
    cx = HALF / 2 + (0 if side == "L" else HALF); fr.alpha_composite(im, (round(cx - im.width / 2), ART_Y + 360))

# ---------------------------------------------------------------- 시간표
T_ID, T_HYP, T_REVEAL = 4.5, 14.5, 23.5
T_IRON, T_DOOM = (23.6, 25.6), (27.0, 29.0)
T_CARDS, CARD_LEN = 34.5, 4.0
T_OUTRO, T_CTA = 50.5, 54.3
# 왼쪽(MCU 영화) 단계: (시작, 끝, 배경, [자세 앞, 뒤], 설명, 소품)
LST = [(4.5, 9.5, "bg_cave", ["ton_t", "mk1_s"], "2008 | 동굴에서 마크1", [("prop", 0, 0.5, "scraps", 4, 86)]),
       (9.5, 14.5, "bg_nycsky", ["irn_fly", "irn_s"], "아이언맨 탄생", [("prop", 0, 0.5, "jetflame", 62, 70)]),
       (14.5, 19.0, "bg_nyc", ["irn_s", "irn_u"], "2012 | 어벤져스", [("text", 0, 1, 52, 14, "AVENGERS", "f")]),
       (19.0, 23.5, "bg_wakfield", ["irn_end_s", "irn_end_u"], "2019 | 엔드게임", [("text", 0.5, 1, 52, 14, "2019", "f")])]
# 오른쪽: 앞 10초 = 공식 설정(빅터 폰 둠), 뒤 9초 = 팬 가설(흑화한 토니?)
RST = [(4.5, 9.5, "bg_latveria", ["doom2_s", "doom2_t"], "닥터 둠 = 빅터 폰 둠", []),
       (9.5, 14.5, "bg_throne", ["doom2_u", "doom2_magic"], "닥터 둠 = 빅터 폰 둠", []),
       (14.5, 19.0, "bg_latveria", ["dmask_s", "dmask_u"], "쇠 가면을 쓴 토니? (가설)", [("text", 0, 1, 120, 30, "?", "f")]),
       (19.0, 23.5, "bg_throne", ["doom2_s", "doom2_magic"], "다른 세계의 흑화한 토니? (가설)", [("text", 0, 1, 120, 30, "?", "f")])]

# ---------------------------------------------------------------- 비교 카드: 사실 / 가설 / 원작을 색과 라벨로 구분
CARDS = [
    dict(border=BLU, blocks=[(("MCU 캐스팅 | 사실 FACT", BLU), "Avengers: Doomsday (2026.12.16 개봉)", ["로버트 다우니 주니어 = '빅터 폰 둠' 역", "(2024년 공식 발표, 같은 배우 / 다른 인물)"]),
                             (("팬 가설 HYPOTHESIS", "#FFE033"), None, ["다른 세계의 흑화한 토니? 공식 설정 아님!"])], art=("irn_s", "?", "doom2_s")),
    dict(border="#FF4A4A", blocks=[(("원작 코믹스 COMICS", "#FF4A4A"), "What If? Iron Man: Demon in an Armor (2010)", ["토니와 둠의 정신이 뒤바뀐 평행세계", "토니가 닥터 둠이 된 세계!"])], art=("ton_s", "<>", "doom2_s")),
    dict(border="#FF4A4A", blocks=[(("원작 코믹스 COMICS", "#FF4A4A"), "Infamous Iron Man (2016~2017)", ["토니가 혼수상태일 때", "빅터 폰 둠이 아이언맨 갑옷을 입었다!"])], art=("doom2_point", "->", "irn_s")),
    dict(border="#FF4A4A", blocks=[(("원작 코믹스 COMICS", "#FF4A4A"), "One World Under Doom (2025)", ["둠이 소서러 슈프림이 되어", "온 세계를 지배하는 이야기"])], art=("doom2_magic", "*", None)),
]
def card(fr, i, t):
    c = CARDS[i]; t0 = T_CARDS + i * CARD_LEN; k = (t - t0) / CARD_LEN
    bg = Image.new("RGBA", (W, ART_H), "#14102a"); d = ImageDraw.Draw(bg)
    for j in range(40): d.point(((j * 211) % W, (j * 97) % ART_H), fill="#5a5080" if (int(t * 3) + j) % 4 else "#FFE033")
    pulse = int((t - t0) / 0.5) % 2
    d.rounded_rectangle((24, 12, W - 24, ART_H - 12), radius=28, outline=c["border"] if pulse else "#FFFFFF", width=10)
    y = 300
    for (lab, col), title, lines in c["blocks"]:
        p = pill(lab, col, 34, maxw=W - 120); bg.alpha_composite(p, ((W - p.width) // 2, y)); y += p.height + 22
        if title:
            f = F(46); tw = f.getlength(title); fs = 46 if tw < W - 120 else int(46 * (W - 120) / tw)
            d.text((W / 2, y + 26), title, font=F(fs), fill=WHT, anchor="mm", stroke_width=5, stroke_fill="#000000"); y += 66
        for j, ln in enumerate(lines):
            f = F(42); fs = 42 if f.getlength(ln) < W - 120 else int(42 * (W - 120) / f.getlength(ln))
            d.text((W / 2, y + 24), ln, font=F(fs), fill=YEL if j == 1 or not title else WHT, anchor="mm", stroke_width=5, stroke_fill="#000000"); y += 58
        y += 26
    small = Image.new("RGBA", (192, 60), (0, 0, 0, 0)); sd = ImageDraw.Draw(small)
    a, mid, b = c["art"]
    if mid == "<>" and k >= 0.5: a, b = b, a
    AL = {"irn_s": "irn_u", "doom2_s": "doom2_t", "ton_s": "ton_t", "doom2_point": "doom2_t", "doom2_magic": "doom2_u"}
    if int((t - t0) / 1.0) % 2: a, b = AL.get(a, a), (AL.get(b, b) if b else b)
    put(small, a, 60, 58)
    if b: put(small, b, 132, 58, flip=True)
    if mid == "?": sd.text((93, 22), "?", fill="#FFE033")
    elif mid == "<>": sd.line((84, 30, 108, 30), fill="#FFE033", width=2); sd.polygon([(84, 26), (78, 30), (84, 34)], fill="#FFE033"); sd.polygon([(108, 26), (114, 30), (108, 34)], fill="#FFE033")
    elif mid == "->": sd.line((84, 30, 106, 30), fill="#FFE033", width=2); sd.polygon([(106, 25), (113, 30), (106, 35)], fill="#FFE033")
    elif mid == "*":
        for j in range(5): ang = t * 1.5 + j * 2 * math.pi / 5; sd.point((round(120 + math.cos(ang) * 22), round(30 + math.sin(ang) * 12)), fill="#5BE36B")
        sd.ellipse((128, 18, 152, 42), fill="#2f5fb8", outline="#1b1630"); sd.ellipse((134, 24, 142, 32), fill="#3fae5a")
    art = small.resize((192 * 5, 60 * 5), Image.NEAREST); bg.alpha_composite(art, ((W - art.width) // 2, ART_H - art.height - 40))
    fr.alpha_composite(bg, (0, ART_Y))

# ---------------------------------------------------------------- 자막 (두 칸에 걸치는 말은 여기서만, 위쪽 전체 폭)
SUBS = [(0.0, T_ID, "아이언맨 배우가 닥터 둠으로!\n둘은 같은 사람일까?", [("닥터 둠", GRN), ("아이언맨", RED), ("같은 사람", YEL)]),
        (4.5, 7.0, "닥터 둠의 진짜 이름은 빅터 폰 둠!", [("빅터 폰 둠", GRN)]),
        (7.0, 9.5, "폭군을 몰아내고 라트베리아의 왕이 됐어", [("라트베리아의 왕", YEL)]),
        (9.5, 12.0, "실험 사고로 다친 얼굴을 철가면으로 가렸지", [("철가면", YEL)]),
        (12.0, T_HYP, "과학도 마법도 최강, 자신을 '둠'이라 불러!", [("과학", YEL), ("마법", GRN)]),
        (T_HYP, 19.0, "여기부터는 팬들의 가설!", [("팬들의 가설", YEL)]),
        (19.0, T_REVEAL, "다른 세계의 토니가 흑화했다면?", [("흑화", GRN)]),
        (T_REVEAL, T_DOOM[1] + 0.1, "두 사람이 하늘에서 내려온다!", [("하늘", YEL)]),
        (T_DOOM[1] + 0.1, T_CARDS, "같은 배우, 다른 운명?\n본명은 빅터 폰 둠!", [("다른 운명", YEL), ("빅터 폰 둠", GRN)]),
        (T_CARDS, T_CARDS + CARD_LEN, "배우는 같아도, 배역은 빅터 폰 둠!", [("빅터 폰 둠", GRN)]),
        (T_CARDS + CARD_LEN, T_CARDS + 3 * CARD_LEN, "원작 코믹스에는 이런 이야기가 있어", [("원작 코믹스", RED)]),
        (T_CARDS + 3 * CARD_LEN, T_OUTRO, "둠은 마침내 세계의 황제까지!", [("세계의 황제", GRN)]),
        (T_OUTRO, T_CTA, "가설일까, 진짜일까? 둠스데이에서 확인하자!", [("둠스데이", GRN)]),
        (T_CTA, DUR, "다음 편: 마블 6편 엔드게임, 구독하고 기다려 줘!", [("마블 6편 엔드게임", YEL)])]
_subc = {}
def sub_img(i):
    if i not in _subc: _subc[i] = subtitle(SUBS[i][2], SUBS[i][3])
    return _subc[i]

OV = {}
def ov():
    if OV: return OV
    lg = E.logo_badge(0.72); OV["logo"] = (lg, (W - lg.width - 28, V.LOGO_Y))
    OV["title"] = stack([(72, [("아이언맨", RED), (" vs ", WHT), ("닥터 둠", GRN)]), (50, [("다른 세계의 같은 토니 스타크?", YEL)]), (36, [("(본명은 ", WHT), ("빅터 폰 둠", GRN), (")", WHT)])], gap=0)
    OV["L_mcu"] = pill("MCU 영화 | 토니 스타크", "#FF4A4A"); OV["R_off"] = pill("공식 설정 OFFICIAL", "#5BE36B"); OV["R_hyp"] = pill("가설 HYPOTHESIS\n흑화한 토니?", "#FFE033")
    OV["R_doom"] = pill("닥터 둠 | 빅터 폰 둠", "#5BE36B"); OV["hand"] = emoji("👉", 64)
    return OV

def sched(lst, t):
    for s in lst:
        if s[0] <= t < s[1]: return s

# ---------------------------------------------------------------- 한 프레임
def divider_with_gaps(fr, bands):
    """가운데 금색 구분선: 전폭 글자(자막·큰 문구) 띠가 있는 높이에서는 끊는다 (글자 위로 선이 지나가지 않게)."""
    d = ImageDraw.Draw(fr); y = ART_Y; ends = ART_Y + ART_H - 1
    for a, b in sorted(bands) + [(ends + 1, ends + 1)]:
        if a > y: d.rectangle((HALF - 4, y, HALF + 3, min(a, ends + 1) - 1), fill="#FFE033"); d.rectangle((HALF - 1, y, HALF, min(a, ends + 1) - 1), fill="#000000")
        y = max(y, b + 1)
def band(im, x, y, pad=10):
    bb = im.getbbox()
    if not bb or x + bb[0] > HALF or x + bb[2] < HALF: return None          # 가운데를 지나지 않는 글자는 그대로
    return (y + bb[1] - pad, y + bb[3] + pad)

def frame(t):
    o = ov(); fr = Image.new("RGBA", (W, H), "#000000"); caps = None; chips = None
    divide = False; texts = []                                          # 구분선은 맨 뒤에(글자 띠는 비워서), 전폭 글자는 그 위에
    if t < T_ID:                                                        # ① 후킹: 같은 배우, 다른 인물?
        for side, bg, poses in (("L", "bg_starklab", ["ton_s", "ton_t"]), ("R", "bg_latveria", ["doom2_s", "doom2_t"])):
            cv, d, _ = half_bg(bg, t, "C"); put(cv, poses[0] if t < 2.2 else poses[1], 96, FOOT, flip=(side == "R"))
            fr.paste(panel(cv, 48, t), (0 if side == "L" else HALF, ART_Y))
        divide = True
        hk = stack([(76, [("같은 배우,", WHT)])] + ([(76, [("다른 운명?", YEL)])] if t >= 1.5 else []), gap=0); texts.append((hk, (0, ART_Y + 400)))
        caps = ("토니 스타크", "빅터 폰 둠"); chips = (o["L_mcu"], o["R_doom"])
    elif t < T_REVEAL:                                                  # ② 왼쪽 영화 / 오른쪽 공식 설정 → 가설
        for side, lst in (("L", LST), ("R", RST)):
            a, b, bg, poses, _, fxl = sched(lst, t); stage_half(fr, side, bg, poses, (t - a) / (b - a), t, a, b, fxl)
        divide = True
        if t < T_HYP: facts(fr, t)
        caps = (sched(LST, t)[4], sched(RST, t)[4]); chips = (o["L_mcu"], o["R_off"] if t < T_HYP else o["R_hyp"])
    elif t < T_CARDS:                                                   # 하이라이트: 회전 하강 + 착지
        spin_drop(fr, "L", "bg_redsky", "irn_s", t, *T_IRON, lambda T: ["irn_s", "irn_u", "irn_s", "irn_t"][int(max(0, T - 26.6) / 1.1) % 4] if T > 26.6 else "irn_s")
        spin_drop(fr, "R", "bg_greensky", "doom2_s", t, *T_DOOM, lambda T: ["doom2_s", "doom2_point", "doom2_u", "doom2_t"][int(max(0, T - 30.0) / 1.1) % 4] if T > 30.0 else "doom2_s")
        divide = True
        big_text(fr, "L", "I am Iron Man", "아임 아이언맨", RED, t, T_IRON[1] + 0.1)
        big_text(fr, "R", "I am Doctor Doom", "아임 닥터 둠", GRN, t, T_DOOM[1] + 0.1)
        caps = ("아이언맨 = 토니 스타크", "닥터 둠 = 빅터 폰 둠")
    elif t < T_OUTRO:                                                   # ③ 사실 / 가설 / 원작 카드
        card(fr, min(3, int((t - T_CARDS) // CARD_LEN)), t)
    else:                                                               # ④ 마무리 훅
        for side, bg, poses in (("L", "bg_redsky", ["irn_s", "irn_u"]), ("R", "bg_greensky", ["doom2_s", "doom2_u"])):
            cv, d, _ = half_bg(bg, t, "C"); put(cv, poses[int((t - T_OUTRO) // 1.0) % 2], 96, FOOT, flip=(side == "R"))
            fr.paste(panel(cv, 48, t), (0 if side == "L" else HALF, ART_Y))
        divide = True
        hk = stack([(66, [("정답은 ", WHT), ("둠스데이", GRN), ("에서!", WHT)]), (46, [("어벤져스: 둠스데이 | 2026.12.16", YEL)])], gap=0); texts.append((hk, (0, ART_Y + 400)))
        if t >= T_CTA:
            pl = Image.new("RGBA", (W, 96), (0, 0, 0, 0)); pd = ImageDraw.Draw(pl); txt = "구독하고 다음 편 보기!"; f = F(48); w = o["hand"].width + 16 + f.getlength(txt); x0 = (W - w) / 2
            pd.rounded_rectangle((x0 - 28, 4, x0 + w + 28, 92), radius=44, fill="#E62117", outline=WHT, width=5); pl.alpha_composite(o["hand"], (round(x0), 48 - o["hand"].height // 2))
            pd.text((x0 + o["hand"].width + 16, 50), txt, font=f, fill=WHT, anchor="lm", stroke_width=4, stroke_fill="#5a0000"); texts.append((pl, (0, ART_Y + 580)))
        caps = ("아이언맨 = 토니 스타크", "닥터 둠 = 빅터 폰 둠")
    if chips:
        put_pill(fr, chips[0], "L", ART_Y + 14); put_pill(fr, chips[1], "R", ART_Y + 14)
    if caps:                                                            # 설명은 라벨 알약 바로 아래 (두 줄 알약이면 그만큼 내려서)
        cy = max(CAP_Y, ART_Y + 14 + max(c.height for c in chips) + 4) if chips else CAP_Y
        for j, cap in enumerate(caps): fr.alpha_composite(fit_line([(cap, RED if j == 0 else GRN)], 42, HALF - 40), (j * HALF, cy))
    for i, (a, b, _, _) in enumerate(SUBS):
        if a <= t < b:
            im = sub_img(i); kk = (t - a) / 0.15
            if kk < 1: sc = 1 + 0.1 * math.sin(math.pi * kk); im = im.resize((round(im.width * sc), round(im.height * sc)), Image.BILINEAR)
            cy = min(SUB_CY, SAFE_BOTTOM - im.height / 2 - 6); texts.append((im, (round(W / 2 - im.width / 2), round(cy - im.height / 2)))); break
    if divide: divider_with_gaps(fr, [b_ for b_ in (band(im, x, y) for im, (x, y) in texts) if b_])
    for im, pos in texts: fr.alpha_composite(im, pos)
    fr.alpha_composite(o["title"], (0, TITLE_Y)); fr.alpha_composite(o["logo"][0], o["logo"][1])
    if t > DUR - FADE: k = (t - (DUR - FADE)) / FADE; fr.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, round(255 * min(1, k)))))
    return fr.convert("RGB")

# ---------------------------------------------------------------- 소리 (v2 와 같은 BGM·효과음, 시각만 새 시간표로)
SFX = [(0.3, "pop"), (1.5, "ting")] + [(f[0], "pop") for f in FACTS] + [(T_ID, "power"), (T_HYP, "ting"), (19.0, "pop")]
SFX += [(s[0] + (s[1] - s[0]) / 2, "clang") for s in LST]
SFX += [(T_IRON[0] - 0.9, "riser"), (T_IRON[1], "thud"), (T_IRON[1] + 0.02, "clang"), (T_IRON[1] + 0.12, "ting"),
        (T_DOOM[0] - 1.0, "riser"), (T_DOOM[1], "thud"), (T_DOOM[1] + 0.02, "ring"), (30.5, "pop"), (32.0, "pop")]
SFX += [(T_CARDS + i * CARD_LEN, "pop") for i in range(4)] + [(T_CARDS + i * CARD_LEN + 2, "ting") for i in range(4)] + [(T_OUTRO, "power"), (T_CTA, "pop")]
V.SFX = SFX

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
    aud = os.path.join(tmp, "a.wav"); V.mix(aud)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vid, "-i", aud, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                    "-movflags", "+faststart", "-t", f"{DUR:.3f}", OUT], check=True)
    return OUT, n, round(time.time() - t0, 1)

if __name__ == "__main__":
    a = sys.argv; od = os.environ.get("OUTDIR", ".")
    if "--frames" in a:
        os.makedirs(od, exist_ok=True)
        for t in a[a.index("--frames") + 1:]: frame(float(t)).save(os.path.join(od, f"doomv3_{t}.png"))
        sys.exit()
    procs = int(a[a.index("--procs") + 1]) if "--procs" in a else 4
    print(json.dumps(render(procs), ensure_ascii=False))
