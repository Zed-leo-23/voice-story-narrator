"""마블 예습 1편 엑스맨 — 30초 완결판 쇼츠 v2 + 영어 자막 병기 (1080x1920, 새 녹음 없음).
7~9·11편 *_short_v2_en_sub.mp4 와 같은 형식: 시리즈 태그 없음 · 로고 아래 2줄 한국어 훅 + 작은 영문 훅 1줄 · 대사마다 한국어 자막 + 그 아래 작은 영어 자막.
릴리스 story-marvel-01 의 full_story.wav 에서 대사 10문장만 골라, 실제 무음 경계(-42dB)에서 잘라 0.1초 간격으로 이어 붙인다.
  0~8초  : 로그의 슬픈 힘 (맨손으로 만지면 힘과 기억을 빨아들임)            — 훅
  8~19초 : 울버린 "내가 지켜 줄게." → 매그니토가 로그를 데려감 → 울버린이 기계를 부숨  — 갈등·클라이맥스
  19~31초: 울버린이 장갑을 벗고 로그의 뺨에 손 → 로그가 눈을 뜸 → 울버린이 쓰러짐 → '자기를 다치게 하면서까지 친구를 구한 거야.' — 마무리
긴 영상 유도 문구·엔딩 카드 없음. 끝은 1.35초 여운(마지막 그림 + 소리만 천천히 사라짐). 컷 전환 효과음 없음.
그림은 8·9·11편과 같은 풀바디 픽셀 몸 틀 (xmen01_short.px.js), 고정 카메라. 1편 본편·기존 1편 쇼츠 파일은 건드리지 않는다.
    node animation/marvel/px_build_08.js animation/marvel/xmen01_short.px.js
    python3 animation/marvel/short_01_v2.py [--plan] [--safe] [--frames 1 7 20] [--sheet34] [--procs 4]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cutengine as E
from cutengine import L3
import long_08                              # 앞 편 소품·배경 움직임·글자 테두리
from long_05 import S, resolve, G

C, lerp, ease = L3.C, L3.lerp, L3.ease

# ---------------------------------------------------------------- 1편 쇼츠 소품 (그 자리에서만 그림, 플래시 없음)
def P_flow(cv, d, x, y, u, T, x1=0, y1=0):
    """힘이 쭈욱: 노랑·보라 작은 점들이 친구 → 로그 쪽으로 흘러간다 (점 모양은 그대로, 위치만)."""
    for j in range(7):
        f = (T * 0.9 + j / 7) % 1.0; px = lerp(x, x1, f); py = lerp(y, y1, f) - math.sin(f * math.pi) * 6
        d.rectangle((px, py, px + 1, py + 1), fill=C("f" if j % 2 else "V"))
def P_train01(cv, d, x, y, u, T, lift=0, glow=0):
    """눈 오는 역의 기차 (회색·파랑 칸 2개). lift 만큼 떠 있는 정지 단계, glow 면 보라 자기장 테두리."""
    yy = y - lift
    for k in range(2):
        xx = x + k * 64
        d.rectangle((xx, yy, xx + 60, yy + 20), fill=C("#8a94b0"), outline=C("k")); d.rectangle((xx, yy + 14, xx + 60, yy + 16), fill=C("b"))
        for w in range(4): d.rectangle((xx + 5 + w * 14, yy + 4, xx + 13 + w * 14, yy + 10), fill=C("c"), outline=C("k"))
        for w in (10, 48): d.ellipse((xx + w - 3, yy + 18, xx + w + 3, yy + 24), fill=C("d"))
    if glow:
        r = int(T * 4) % 2
        d.rectangle((x - 3 - r, yy - 3 - r, x + 127 + r, yy + 27 + r), outline=C("V"))
def P_machine01(cv, d, x, y, u, T, stage=0):
    """매그니토의 기계: 0 = 기둥 + 큰 고리 + 돌아가는 불빛 점 (불빛만 자리 바꿈), 1 = 부서진 조각들이 바닥에."""
    if stage == 0:
        d.rectangle((x - 3, y + 22, x + 3, 96), fill=C("e"), outline=C("k"))
        d.ellipse((x - 26, y - 26, x + 26, y + 26), outline=C("W"), width=3)
        for j in range(8):
            a = (j + int(T * 6)) * math.pi / 4; px, py = x + math.cos(a) * 25, y + math.sin(a) * 25
            d.rectangle((px - 1, py - 1, px + 1, py + 1), fill=C("c" if j % 2 else "f"))
        d.line((x, y - 26, x, y - 34), fill=C("W"), width=2); d.ellipse((x - 2, y - 37, x + 2, y - 33), fill=C("r"))
    else:
        for k, (dx, dy, w) in enumerate(((-30, 88, 12), (-12, 92, 8), (8, 90, 14), (26, 93, 9), (40, 89, 7))):
            d.arc((x + dx - w, dy - w // 2, x + dx + w, dy + w // 2), 180, 360, fill=C("W"), width=2)
        d.rectangle((x - 3, 84, x + 3, 96), fill=C("e"), outline=C("k"))
def P_bed01(cv, d, x, y, u, T):
    d.rectangle((x, y, x + 54, y + 6), fill=C("w"), outline=C("k")); d.rectangle((x, y - 4, x + 10, y), fill=C("i"), outline=C("k"))
    d.rectangle((x + 3, y + 6, x + 6, 96), fill=C("e")); d.rectangle((x + 48, y + 6, x + 51, 96), fill=C("e"))
def P_gloves01(cv, d, x, y, u, T):
    """울버린이 벗어 놓은 파란 장갑 두 짝 (바닥)."""
    for dx in (0, 9): d.rounded_rectangle((x + dx, y, x + dx + 7, y + 4), 2, fill=C("b"), outline=C("k")); d.rectangle((x + dx + 6, y - 1, x + dx + 8, y + 1), fill=C("b"))
def P_dizzy01(cv, d, x, y, u, T):
    """어질어질 별 3개 (5px 마름모 별 + 검은 테두리)가 누운 머리 위를 빙글빙글."""
    for j in range(3):
        a = T * 5 + j * 2.1; px, py = round(x + math.cos(a) * 9), round(y + math.sin(a) * 3)
        d.polygon([(px, py - 3), (px + 3, py), (px, py + 3), (px - 3, py)], fill=C("k"))
        d.polygon([(px, py - 2), (px + 2, py), (px, py + 2), (px - 2, py)], fill=C("f" if j % 2 else "y"))
def P_hearts01(cv, d, x, y, u, T):
    for j in range(3):
        yy = y - ((T * 6 + j * 7) % 18); xx = x + j * 10; d.ellipse((xx - 3, yy - 2, xx, yy + 1), fill=C("a")); d.ellipse((xx, yy - 2, xx + 3, yy + 1), fill=C("a")); d.polygon([(xx - 3, yy), (xx + 3, yy), (xx, yy + 4)], fill=C("a"))
import math
for _n, _f in list(globals().items()):
    if _n.startswith("P_"): L3.PROPS[_n[2:]] = _f
L3.AMB.update({"bg_snow01": "snow", "bg_station01": "snow", "bg_liberty01": "stars", "bg_dawn01": "day"})

# ---------------------------------------------------------------- 대사 (원본 시작, 끝, 한국어 자막, 영어 자막) — full_story.wav 무음(-42dB) 경계
SEGS = [
    (73.79, 76.71, "로그에게는 아주 슬픈 힘이 있었어.", "Rogue had a very sad power."),
    (77.35, 79.35, "누군가의 피부를 맨손으로 만지면,", "If she touched someone's skin with her bare hand,"),
    (79.70, 83.18, "그 사람의 힘과 기억을 쭈욱 빨아들이게 되는 거야.", "she would drain their power and memories."),
    (344.81, 346.49, "내가 지켜 줄게.", "I'll protect you."),
    (348.63, 353.34, "매그니토가 나타나 기차를 쇠붙이째로 붙잡고 로그를 데려가 버렸어.", "Magneto grabbed the whole train and took Rogue away."),
    (424.10, 428.43, "그 틈에 울버린이 쇠 발톱으로 기계를 와장창 부숴 버렸어!", "Then Wolverine smashed the machine with his claws!"),
    (439.79, 444.33, "울버린은 장갑을 벗고, 로그의 뺨에 자기 손을 가만히 댔어.", "Wolverine took off his gloves and gently touched her cheek."),
    (453.06, 454.83, "로그는 눈을 번쩍 떴어.", "Rogue's eyes flew open."),
    (455.50, 457.58, "대신 울버린이 털썩 쓰러졌지.", "But Wolverine collapsed instead."),
    (463.51, 466.07, "자기를 다치게 하면서까지 친구를 구한 거야.", "He saved his friend, even though it hurt him."),
]
VOICE = {3: "아빠"}

# ---------------------------------------------------------------- 그림 (컷 = 대사 한 줄, 정지 단계로 나눔)
BED = 92                       # 침대 왼쪽 x (로그 머리가 왼쪽 끝)
WLX, WLY = 18, 64              # 컷 8·9: 누운 울버린 wlv_down (62x32, 머리가 오른쪽 = 침대 쪽). 바닥 y95 = 침대 다리 밑동·서 있는 발과 같은 선, 왼쪽 여백 18 (바닥의 장갑 x2~18 과 겹치지 않게)
RSX, RSY = 80, 42              # 컷 8·9: 침대 왼쪽 가장자리에 걸터앉은 로그 (엉덩이가 매트리스 y76, 다리는 침대 왼쪽으로 늘어뜨림)
STX, STY = 66, 62              # 누운 울버린 머리 위 어지러움 별 (5px 별 3개)
SPECS = [
 # 0 로그의 슬픈 힘 (눈 나라, 맨손)
 S("bg_snow01", [[(0, 78, G, "rog_sad")]], [("text", 0.05, 1, 128, 40, "ROGUE", "V")], [(0.05, "ting")]),
 # 1 맨손으로 만지면: 로그가 친구에게 손을 내민다
 S("bg_snow01", [[(0, 44, G, "rog_reach")], [(0, 108, G, "boy_hand!")]], [("text", 0.1, 1, 70, 26, "BARE HAND", "f")], [(0.1, "pop")]),
 # 2 힘과 기억을 빨아들임: 친구는 어질어질(별), 반짝이 점이 로그 쪽으로
 S("bg_snow01", [[(0, 44, G, "rog_wow")], [(0, 112, G, "boy_hand!"), (0.25, 112, G, "boy_dizzy!")]],
   [("prop", 0.25, 1, "flow", 128, 64, 70, 64), ("stars", 0.25, 1, 136, 42)], [(0.25, "boing")]),
 # 3 울버린: "내가 지켜 줄게." (기차역, 입모양 L0/L1/L2)
 S("bg_station01", [[(0, 50, G, "wlv_t~")], [(0, 110, G, "rgl_sad!"), (0.55, 110, G, "rgl_smile!")]],
   [("prop", 0.55, 1, "hearts01", 120, 44)], [(0.55, "ting")]),
 # 4 매그니토가 기차를 붙잡고 로그를 데려감 (정지 단계: 등장 → 기차가 뜸 → 로그가 보라 빛에 싸여 매그니토 곁으로)
 S("bg_station01", [[(0, 16, G, "wlv_s"), (0.6, 16, G, "wlv_u")], [(0, 70, G, "rgl_sad"), (0.6, 70, G, "rgl_sad"), (0.601, 104, G - 12, "rgl_sad")], [(0, 138, G, "mag_power!")]],
   [("prop", 0, 0.3, "train01", 0, 62, 0, 1), ("prop", 0.3, 1, "train01", 0, 62, 8, 1), ("text", 0.02, 0.6, 122, 32, "MAGNETO", "r"), ("glow", 0.6, 1, 128, 60, 16, 18, "V")],
   [(0.02, "power"), (0.3, "clang"), (0.6, "pop")]),
 # 5 울버린이 쇠 발톱으로 기계를 와장창 (자유의 여신상 꼭대기, 밤) — 로그는 기계 고리 한가운데
 S("bg_liberty01", [[(0, 16, G, "wlv_claw"), (0.38, 16, G, "wlv_claw"), (0.4, 66, G, "wlv_slash")],
                    [(0, 116, G - 8, "rgl_tied"), (0.62, 116, G - 8, None)], [(0.62, 110, 44, "lie:rgl_sleep")]],
   [("prop", 0, 0.6, "machine01", 140, 52, 0), ("prop", 0.6, 1, "machine01", 140, 52, 1), ("pow", 0.58, 130, 54, "W"), ("text", 0.62, 1, 112, 16, "CRASH!", "f")],
   [(0.0, "clang"), (0.58, "bonk")]),
 # 6 장갑을 벗고 로그의 뺨에 손 (날이 밝은 꼭대기) — 장갑은 바닥 소품으로
 S("bg_dawn01", [[(0, 50, G, "wlv_s"), (0.3, 50, G, "wlv_bare"), (0.55, 50, G, "wlv_touch")], [(0, BED + 2, 32, "lie:rgl_sleep")]],
   [("prop", 0, 1, "bed01", BED, 76), ("prop", 0.3, 1, "gloves01", 2, 92)], [(0.3, "pop"), (0.55, "ting")]),
 # 7 로그가 눈을 번쩍
 S("bg_dawn01", [[(0, 50, G, "wlv_touch")], [(0, BED + 2, 32, "lie:rgl_sleep"), (0.15, BED + 2, 32, "lie:rgl_awake")]],
   [("prop", 0, 1, "bed01", BED, 76), ("prop", 0, 1, "gloves01", 2, 92), ("tw", 0.15, 100, 60), ("tw", 0.3, 112, 58), ("bubble", 0.15, 1, 104, 40, "!")], [(0.15, "ting")]),
 # 8 대신 울버린이 털썩 (컷 시작부터 바닥에 누운 wlv_down + 머리 위 어지러움 별), 로그는 침대에서 일어나 가장자리에 걸터앉아 걱정스레 내려다봄
 S("bg_dawn01", [[(0, WLX, WLY, "wlv_down")], [(0, BED + 2, 32, "lie:rgl_awake"), (0.45, BED + 2, 32, None)], [(0.45, RSX, RSY, "rgl_bedsit_sad!")]],
   [("prop", 0, 1, "bed01", BED, 76), ("prop", 0, 1, "gloves01", 2, 92), ("prop", 0, 1, "dizzy01", STX, STY)], [(0.0, "boing"), (0.45, "pop")]),
 # 9 자기를 다치게 하면서까지 친구를 구했다 (바닥에 누운 울버린을 침대 가장자리에 걸터앉은 로그가 내려다보며 미소)
 S("bg_dawn01", [[(0, WLX, WLY, "wlv_down")], [(0, RSX, RSY, "rgl_bedsit_smile!")]],
   [("prop", 0, 1, "bed01", BED, 76), ("prop", 0, 1, "gloves01", 2, 92), ("prop", 0.2, 1, "hearts01", 70, 62), ("text", 0.2, 1, 70, 18, "TRUE FRIEND", "f")], [(0.2, "ting")]),
]

def cuts(ep):
    out = []
    for i, (a, b, ko, en) in enumerate(SEGS):
        s = [1, a, b, ko, VOICE.get(i, "reviewer")]
        out.append({"sc": i + 1, "a": a, "b": b, "s": [s]})
    return out

EP = E.Episode(rec="marvel-01", voice="full_story.wav", out="marvel01_short_v2_en_sub.mp4", layout="short", specs=SPECS,
               label="마블 예습 1편 · 엑스맨", cuts=cuts)
EP.sway, EP.logo, EP.rev = False, False, "1.s3"
resolve(EP)

# ---------------------------------------------------------------- 쇼츠 화면·소리 (11편 highlight_11_v2 와 같은 틀)
import json, time, wave, tempfile, subprocess
import numpy as np
from PIL import Image, ImageDraw
from multiprocessing import Pool
import highlight_08 as H
from highlight_08 import W, ART_Y, ART_H, LOGO_Y, SAFE_TOP, CROP34, F
from cutengine import A

FPS, SR = 30, 44100
GAP, TAIL = 0.10, 1.35
OUT = os.path.join(E.ROOT, "recordings", "marvel-01", "marvel01_short_v2_en_sub.mp4")
SHEET34 = os.path.join(E.ROOT, "recordings", "marvel-01", "marvel01_short_v2_en_sub_crop_3x4.png")
TITLE = [[("만지면 ", "#FFFFFF"), ("힘을 빼앗는", "#C9A6FF"), (" 소녀", "#FFFFFF")],
         [("울버린", "#FFE033"), ("은 왜 ", "#FFFFFF"), ("손을 내밀었을까?", "#FF5A5A")]]
EN_HOOK = "Her touch drains power. Why did Wolverine reach out?"
EN_FONT, EN_HOOK_SIZE, EN_SUB_SIZE, EN_COL = "NanumGothic-ExtraBold.ttf", 36, 40, "#ECECEC"   # 한국어 자막 68px 의 약 59%
LOGO_SCALE, LOGO_MARGIN = 0.78, 36
EP.keywords = ["슬픈 힘", "맨손으로", "힘과 기억을", "지켜 줄게", "매그니토가", "쇠 발톱으로", "장갑을 벗고", "번쩍", "털썩", "친구를 구한"]

OUTS = []; t = 0.0
for a, b, ko, en in SEGS: OUTS.append((t, t + (b - a), a, b, ko, en)); t += (b - a) + GAP
DUR = round(OUTS[-1][1] + TAIL, 3)

def src_time(t):
    """출력 시각 → 원본 시각 (대사 사이 0.1초는 다음 대사 첫 그림, 끝 여운은 마지막 그림)."""
    for i, (o0, o1, a, b, *_) in enumerate(OUTS):
        if t < o1: return a + max(0.0, t - o0), i
        if i + 1 < len(OUTS) and t < OUTS[i + 1][0]: return OUTS[i + 1][2], i + 1
    return OUTS[-1][3] - 0.02, len(OUTS) - 1

def en_line_block(text, size, maxw=W - 120, stroke=3):
    """작은 영어 글줄: 연회색 + 검은 테두리. 폭을 넘으면 낱말 경계에서 2줄로 나눈다."""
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
    """읽는 속도에 맞춰 글자가 왼쪽 윗줄부터 차례로 밝아진다 (아직 안 읽은 부분은 조금 어둡게)."""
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
    kk = (t - OUTS[i][0]) / 0.15                                        # 대사가 바뀌면 자막이 톡 튀어나오며 이어진다
    if 0 <= kk < 1: sc = 1 + 0.12 * math.sin(math.pi * kk); im = im.resize((round(im.width * sc), round(im.height * sc)), Image.BILINEAR)
    cy = H.sub_cy(im.height); sy = round(cy - im.height / 2); fr.alpha_composite(im, (round(W / 2 - im.width / 2), sy))
    en = o["en_subs"][i]; ey = sy + im.getbbox()[3] + 14                # 영어 자막: 한국어 자막 바로 아래
    fr.alpha_composite(en, ((W - en.width) // 2, ey))
    fr.alpha_composite(o["logo"], o["logo_xy"])                         # 로고: 오른쪽 위 고정
    hy = round(max(o["title_y"] - (1 - min(1, t / 0.4)) ** 3 * 60, o["title_min"]))
    fr.alpha_composite(o["title"], (0, hy))
    eh = hy + o["title"].getbbox()[3] + 8
    fr.alpha_composite(o["en_hook"], ((W - o["en_hook"].width) // 2, eh))
    BOXES.update(logo=(LOGO_Y, LOGO_Y + o["logo"].height), title=(hy + o["title"].getbbox()[1], hy + o["title"].getbbox()[3]),
                 en_hook=(eh, eh + o["en_hook"].height), art=(ART_Y, ART_Y + ART_H), ko_sub=(sy, sy + im.height), en_sub=(ey, ey + en.height))
    return fr.convert("RGB")

def cut_sfx():
    """컷 안 동작 효과음 (원본 시각 → 출력 시각). 컷 전환 효과음은 없음."""
    ev = []
    for i, (o0, o1, a, b, *_) in enumerate(OUTS):
        for k, kind in EP.specs[i]["sfx"]:
            ev.append((o0 + k * (o1 - o0), kind))
    return ev

def audio(path):
    """대사 10개를 0.1초 간격으로 잇고(이음새 10ms 페이드), BGM 은 대사 아래로 -12dB, 컷 안 동작에만 작은 효과음."""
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
    fi = int(0.05 * SR); out[:fi] *= np.linspace(0, 1, fi); fo = int(TAIL * SR); out[-fo:] *= np.linspace(1, 0, fo) ** 1.5    # 끝 여운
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
    """모든 대사 시점에서 요소 위·아래 y 를 모아, 3:4 크롭(y240~1680)·제목 y290 아래를 확인."""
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
    if "--sheet34" in a:      # 3:4 크롭 검증 시트: 시점마다 전체(왼쪽) + 크롭(오른쪽), 크롭 선(청록)·세이프존(빨강)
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
