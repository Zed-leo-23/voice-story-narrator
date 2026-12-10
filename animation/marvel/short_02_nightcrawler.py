"""마블 예습 2편 엑스맨 2 — 30초 완결형 인스타 릴스 **나이트크롤러 판** (1080x1920, 새 녹음 없음).
2026-12-10 사용자 지시: "둠스데이에선 그 순간이동하는 캐릭터가 메인이라 2편에서 나오는 그 캐릭터 중심으로"
 → 주제를 '진 그레이 희생'에서 '나이트크롤러(순간이동)'로 바꾼 판. 그림·자막·커버 모두 이 캐릭터 중심으로 새로 만들었다.

1편 릴스(short_01_v2)와 같은 형식: 시리즈 태그 없음 · 왼쪽 위 빨간 배지(둠스데이 개봉 전 마블 예습) · 오른쪽 위 로고 ·
로고 아래 2줄 한국어 훅 + 작은 영문 훅 1줄 · 대사마다 한국어 자막 + 그 아래 작은 영어 자막.

릴리스 story-marvel-02 의 full_story.wav 에서 나이트크롤러 장면 문장만 골라, 실제 무음 경계에서 잘라 0.1초 간격으로 잇는다.
컷 경계는 모두 full_story.wav 실측값(faster-whisper small word_timestamps + silencedetect, 2026-12-10 재측정).
문장 안의 긴 쉼(0.5~1.2초)은 잘라 내되 **말은 한 글자도 빼지 않는다** — 화면 자막 = 그 컷에서 실제로 들리는 말 전체.
  0.0~4.8초  미국에서 제일 중요한 사람, 대통령이 사는 하얀 집에 누군가 몰래 들어온 거야.  [src 25.03~29.83]
  4.9~9.1초  그런데 이 침입자는 펑! 하고 파란 연기와 함께 사라졌다가                    [src 30.42~32.19 + 32.69~35.12]
  9.2~11.3초 순간이동을 하는 돌연변이었지.                                             [src 39.29~41.41]
 11.4~14.9초 경호원들이 아무리 잡으려 해도 잡을 수가 없었어.                            [src 41.91~45.42]
 15.0~18.9초 스톰과 진 그레이가 오래된 성당에서 그를 찾아 냈는데                        [src 93.46~97.32]
 19.0~21.5초 생긴 건 파란 피부에 뾰족한 꼬리, 노란 눈이라서                            [src 97.95~100.49]
 21.6~22.9초 이름은 나이트크롤러.                                                     [src 108.11~109.43]
 23.0~28.2초 누군가 제 머릿속에 들어와서, 제 몸을 마음대로 움직였어요.                   [src 117.95~120.59 + 121.13~123.68]
긴 영상 유도 문구·엔딩 카드 없음. 끝은 1.35초 여운. 컷 전환 효과음 없음. 고정 카메라, 유혈 없음.
그림: animation/marvel/nc_sprites.py 가 만든 nc_*·gd_*·bg_wh_*·bg_church (48x48 몸 틀, 1편과 같은 비율).
    python3 animation/marvel/nc_sprites.py
    python3 animation/marvel/short_02_nightcrawler.py [--plan] [--safe] [--frames 1.0 6.0] [--sheet34] [--procs 4]
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cutengine as E
from cutengine import L3
import long_08
from long_05 import S, resolve, G

C, lerp, ease = L3.C, L3.lerp, L3.ease

# ---------------------------------------------------------------- 소품 (정지 그림의 단계만 바뀐다, 화면 플래시 없음)
def P_bamf(cv, d, x, y, u, T, size=1.0, grow=1.0):
    """펑! 보라 연기: 여러 덩어리가 붙었다 부풀었다가 옅어지는 그림 (모양은 그대로, 크기만)"""
    k = min(1.0, u * grow); r = (4 + 11 * k) * size
    fade = max(0.0, (u - 0.55) / 0.45)                       # 뒤로 갈수록 작은 덩어리만 남긴다
    lobes = [(-0.42, 0.02, 0.62), (0.42, 0.06, 0.58), (0.0, -0.36, 0.66), (0.06, 0.34, 0.5), (-0.1, 0.08, 0.55)]
    for i, (dx, dy, sc) in enumerate(lobes):
        if fade > 0.55 and i > 1: continue
        rr = r * sc; cx = x + dx * r; cy = y + dy * r
        d.ellipse((cx - rr, cy - rr * 0.85, cx + rr, cy + rr * 0.85), fill=C("v"))
    d.ellipse((x - r * 0.55, y - r * 0.5, x - r * 0.05, y + r * 0.02), fill=C("V"))     # 밝은 연기 (왼쪽 위)
    d.ellipse((x - r * 0.18, y - r * 0.58, x + r * 0.22, y - r * 0.12), fill=C("V"))
    for j in range(6):                                       # 연기 알갱이 (모양 고정, 위치만)
        a = j * 1.05 + u * 1.6
        d.point((round(x + math.cos(a) * r * 1.2), round(y + math.sin(a) * r * 0.9)), fill=C("V" if j % 2 else "v"))

def P_bamf_ring(cv, d, x, y, u, T, size=1.0):
    """나타날 때 퍼지는 보라 테두리 고리 (정지 단계)"""
    r = (3 + 20 * min(1.0, u)) * size
    d.ellipse((x - r, y - r * 0.8, x + r, y + r * 0.8), outline=C("V" if u < 0.6 else "v"))
    d.ellipse((x - r * 0.7, y - r * 0.55, x + r * 0.7, y + r * 0.55), outline=C("u"))
def P_mind(cv, d, x, y, u, T, n=3):
    """머릿속에 들어온 누군가: 머리 위로 도는 보라 소용돌이 + 위에서 내려오는 보랏빛 손 (모양 고정, 크기·위치만)"""
    for j in range(n):
        r = 5 + j * 4; yy = y - 2 - j * 4
        d.ellipse((x - r, yy - r * 0.42, x + r, yy + r * 0.42), outline=C("v" if j % 2 else "V"))
    for j in range(6):                                        # 도는 점
        a = T * 2.2 + j * 1.05
        d.point((round(x + math.cos(a) * (9 + (j % 3) * 3)), round(y - 4 + math.sin(a) * 4)), fill=C("V"))
    if u > 0.18:                                              # 위에서 내려오는 손 (누군가)
        k = min(1.0, (u - 0.18) * 1.7); hx = x + 12; hy = y - 34 + 18 * k
        d.rectangle((hx - 3, hy - 12, hx + 3, hy), fill=C("v"))          # 팔
        d.rectangle((hx - 5, hy, hx + 5, hy + 5), fill=C("v"))           # 손바닥
        for f in range(3):                                               # 손가락 (아래로)
            d.rectangle((hx - 4 + f * 4, hy + 5, hx - 2 + f * 4, hy + 9), fill=C("v"))
        d.point((hx - 1, hy + 2), fill=C("V")); d.point((hx + 2, hy + 1), fill=C("V"))
def P_tail_arrow(cv, d, x, y, u, T):
    """꼬리를 가리키는 작은 화살 (모양 고정)"""
    d.line((x, y, x + 10, y + 5), fill=C("y")); d.polygon([(x + 10, y + 5), (x + 6, y + 1), (x + 6, y + 9)], fill=C("y"))
import math
for _n, _f in list(globals().items()):
    if _n.startswith("P_"): L3.PROPS[_n[2:]] = _f
L3.AMB.update({"bg_wh_lawn": "quiet", "bg_wh_room": "quiet", "bg_church": "quiet"})

# 인물 뒤(prop)뿐 아니라 인물 **앞**에도 소품을 그릴 수 있게 fx 한 갈래를 더한다:
#   ("post_prop", t0, t1, 이름, x, y, ...) — cutengine 은 prop/clouds 가 아닌 fx 를 인물 뒤에 그린다.
_fx_orig = L3.fx
def _fx(cv, d, T, k, e, a, b):
    if e[0] == "post_prop":
        if e[1] <= k < e[2]: L3.PROPS[e[3]](cv, d, e[4], e[5], (k - e[1]) / max(1e-6, e[2] - e[1]), T, *e[6:])
        return
    return _fx_orig(cv, d, T, k, e, a, b)
L3.fx = _fx

# 사라지는 반짝이 가루도 이 장면은 보랏빛으로 (cutengine 기본은 주황·노랑)
def _dust(self, cv, d, name, x, y, flip, stage, T):
    im = L3.img(name)
    if im.size == (50, 50): im = im.resize((60, 60), Image.NEAREST); x -= 5; y -= 10
    if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    a = np.asarray(im).copy(); keep = {1: 0.75, 2: 0.4, 3: 0.0}[stage]
    h = a.shape[0]; cut = int(h * (1 - keep))
    a[:cut, :, 3] = 0; a[cut:, :, 3] = (a[cut:, :, 3] * (0.85 if stage == 1 else 0.6)).astype(np.uint8)
    cv.alpha_composite(Image.fromarray(a), (int(round(x)), int(round(y))))
    w = a.shape[1]
    for j in range(18 + stage * 6):
        px = x + (j * 7) % w + ((T * 6 + j * 3) % 10); py = y + cut - ((T * 10 + j * 5) % (cut + 12)) + 4
        d.point((round(px), round(py)), fill=C("V" if j % 3 else "u"))
E.Episode.dust = _dust

# ---------------------------------------------------------------- 대사 (잘라 쓸 원본 구간들, 한국어 자막, 영어 자막)
SEGS = [
    ([(25.03, 29.83)], "미국에서 제일 중요한 사람, 대통령이 사는 하얀 집에 누군가 몰래 들어온 거야.",
     "The most important man in America — someone slipped into the President's White House."),
    ([(35.40, 35.96), (37.02, 38.57)], "펑! 하고 다른 곳에 나타났어.",
     "BAMF! — he vanished and popped up somewhere else."),
    ([(39.17, 41.48)], "순간이동을 하는 돌연변이었지.",
     "—a mutant who can teleport."),
    ([(41.80, 45.42)], "경호원들이 아무리 잡으려 해도 잡을 수가 없었어.",
     "No matter how hard the guards chased, they never caught him."),
    ([(93.46, 97.32)], "스톰과 진 그레이가 오래된 성당에서 그를 찾아 냈는데",
     "Storm and Jean Grey found him in an old church—"),
    ([(97.95, 102.97)], "생긴 건 파란 피부에 뾰족한 꼬리, 노란 눈이라서 조금 무서웠지만",
     "blue skin, a pointed tail, yellow eyes — a little scary, but—"),
    ([(108.11, 109.45)], "이름은 나이트크롤러.",
     "His name is Nightcrawler."),
    ([(117.95, 120.59), (121.13, 124.00)], "누군가 제 머릿속에 들어와서, 제 몸을 마음대로 움직였어요.",
     "Someone got inside my head and moved my body."),
]
VOICE = {}

# ---------------------------------------------------------------- 그림 (컷 = 대사 한 줄, 정지 단계로 나눔). 발 높이 = 40
YS = 40
SPECS = [
 # 0 밤의 백악관 앞 — 나이트크롤러가 담장을 따라 몰래 들어온다 (경호원은 등을 돌리고 순찰)
 S("bg_wh_lawn", [[(0, -26, YS, "nc_w1"), (0.2, 16, YS, "nc_w2"), (0.42, 52, YS, "nc_w1"), (0.62, 76, YS, "nc_w2"), (0.82, 84, YS, "nc_s")],
                  [(0, 98, YS, "gd_w1"), (0.5, 112, YS, "gd_w2"), (0.86, 112, YS, "gd_s")]],
   [("tw", 0.24, 60, 30), ("tw", 0.66, 104, 26), ("prop", 0.9, 1, "bamf", 96, 62, 0.5, 1.6)],
   [(0.2, "pop"), (0.9, "bamf")]),
 # 1 집무실 — 사라진 자리(왼쪽 연기)와 새로 나타난 자리(오른쪽 연기)
 S("bg_wh_room", [[(0, 34, YS, "gd_wow!"), (0.55, 34, YS, "gd_s!")],
                  [(0, 112, YS, "nc_s"), (0.9, 112, YS, "nc_wow")]],
   [("prop", 0, 0.55, "bamf", 60, 62, 0.7, 1.4), ("prop", 0, 0.5, "bamf", 137, 62, 1.2, 2.0), ("tw", 0.3, 96, 24)],
   [(0.0, "bamf"), (0.12, "ting")]),
 # 2 순간이동 — 경호원이 손전등을 든 채 굳은 얼굴로 그를 본다
 S("bg_wh_room", [[(0, 34, YS, "gd_grab!"), (0.45, 34, YS, "gd_wow!"), (0.8, 34, YS, "gd_grab!")],
                  [(0, 112, YS, "nc_s"), (0.4, 112, YS, "nc_wow"), (0.75, 112, YS, "nc_s")]],
   [("tw", 0.2, 100, 24), ("tw", 0.55, 124, 30), ("tw", 0.85, 108, 22)],
   [(0.2, "ting"), (0.85, "pop")]),
 # 3 경호원 둘이 덤비지만 번번이 빈 연기만 움켜쥔다
 S("bg_wh_room", [[(0, 54, YS, "gd_grab"), (0.34, 54, YS, "gd_wow"), (0.7, 62, YS, "gd_grab")],
                  [(0, 116, YS, "gd_grab!"), (0.5, 116, YS, "gd_wow!")],
                  [(0, 88, YS, "nc_s"), (0.2, 88, YS, "dust1:nc_s"), (0.3, 88, YS, "dust2:nc_s"), (0.38, 88, YS, None),
                   (0.62, 22, YS, "nc_s"), (0.8, 22, YS, "dust1:nc_s"), (0.9, 22, YS, "dust2:nc_s")]],
   [("prop", 0.18, 0.62, "bamf", 113, 62, 0.9, 1.2), ("post_prop", 0.18, 0.55, "bamf", 113, 62, 1.2, 1.4),
    ("prop", 0.6, 1, "bamf", 47, 62, 0.9, 1.2), ("post_prop", 0.6, 0.95, "bamf", 47, 62, 1.2, 1.4)],
   [(0.2, "bamf"), (0.44, "bonk"), (0.62, "bamf"), (0.84, "bonk")]),
 # 4 오래된 성당 — 스톰과 진 그레이가 촛불 아래 웅크린 그를 찾아낸다
 S("bg_church", [[(0, -30, YS, "stm_w1"), (0.3, 6, YS, "stm_w2"), (0.55, 10, YS, "stm_s")],
                 [(0, -50, YS, "jen_w1"), (0.35, 34, YS, "jen_w2"), (0.6, 42, YS, "jen_look")],
                 [(0, 126, YS, "nc_crouch"), (0.55, 126, YS, "nc_crouch"), (0.9, 126, YS, "nc_sad")]],
   [("tw", 0.3, 72, 18), ("tw", 0.6, 46, 40), ("tw", 0.85, 150, 40)],
   [(0.3, "pop"), (0.9, "ting")]),
 # 5 파란 피부·뾰족한 꼬리·노란 눈 (가까이 — 카메라가 그를 비춘다)
 S("bg_church", [[(0, -6, YS, "stm_s"), (0.5, -6, YS, "jen_s")],
                 [(0, 112, YS, "nc_s"), (0.35, 112, YS, "nc_wow"), (0.7, 112, YS, "nc_sad"), (0.92, 112, YS, "nc_s")]],
   [("tw", 0.15, 100, 24), ("tw", 0.45, 118, 22), ("tw", 0.62, 140, 58), ("tw", 0.85, 106, 30)],
   [(0.15, "ting"), (0.62, "ting"), (0.92, "pop")]),
 # 6 이름 공개 — 정중히 손을 흔드는 나이트크롤러
 S("bg_church", [[(0, 6, YS, "stm_s"), (0.5, 6, YS, "stm_t")], [(0, 44, YS, "jen_look")],
                 [(0, 116, YS, "nc_wave"), (0.5, 116, YS, "nc_t"), (0.85, 116, YS, "nc_wave")]],
   [("tw", 0.1, 134, 26), ("tw", 0.45, 100, 20), ("tw", 0.8, 130, 32)],
   [(0.1, "ting"), (0.85, "pop")]),
 # 7 누군가 머릿속에 들어와 조종했다 — 머리를 감싸고, 보랏빛 소용돌이와 내려오는 손
 S("bg_church", [[(0, 10, YS, "stm_sad"), (0.55, 8, YS, "stm_s")],
                 [(0, 128, YS, "jen_sad"), (0.55, 130, YS, "jen_look!")],
                 [(0, 84, YS, "nc_sad"), (0.28, 84, YS, "nc_head"), (0.62, 84, YS, "nc_glow"), (0.88, 84, YS, "nc_head")]],
   [("prop", 0.26, 1, "mind", 108, 52, 3), ("tw", 0.1, 52, 24), ("tw", 0.7, 120, 24)],
   [(0.26, "power"), (0.62, "power"), (0.9, "ting")]),
]

def cuts(ep):
    out = []
    for i, (rngs, ko, en) in enumerate(SEGS):
        a = rngs[0][0]; b = rngs[-1][1]
        out.append({"sc": i + 1, "a": a, "b": b, "s": [[1, a, b, ko, VOICE.get(i, "reviewer")]]})
    return out

EP = E.Episode(rec="marvel-02", voice="full_story.wav", out="marvel02_short_v2_en_sub.mp4", layout="short", specs=SPECS,
               label="마블 예습 2편 · 엑스맨 2", cuts=cuts)
EP.sway, EP.logo, EP.rev = False, False, "2.nc1"
resolve(EP)

# ---------------------------------------------------------------- 쇼츠 화면·소리 (1편과 같은 틀)
import json, time, wave, tempfile, subprocess
import numpy as np
from PIL import Image, ImageDraw
from multiprocessing import Pool
import highlight_08 as H
from highlight_08 import W, ART_Y, ART_H, LOGO_Y, SAFE_TOP, CROP34, F
from cutengine import A
A.BGM = os.path.join(E.ROOT, "animation", "music", "pad02.wav")

FPS, SR = 30, 44100
GAP, TAIL = 0.10, 1.35
OUT = os.path.join(E.ROOT, "recordings", "marvel-02", "marvel02_short_v2_en_sub.mp4")
SHEET34 = os.path.join(E.ROOT, "recordings", "marvel-02", "marvel02_short_v2_en_sub_crop_3x4.png")
TITLE = [[("백악관을 뚫은 ", "#FFFFFF"), ("순간이동", "#7FD0FF")],
         [("돌연변이, 정체가 ", "#FFFFFF"), ("누구길래?", "#FF5A5A")]]
BADGE = "둠스데이 개봉 전 · 마블 예습"
EN_HOOK = "Before Doomsday: the teleporting mutant."
EN_FONT, EN_HOOK_SIZE, EN_SUB_SIZE, EN_COL = "NanumGothic-ExtraBold.ttf", 36, 40, "#ECECEC"
LOGO_SCALE, LOGO_MARGIN = 0.78, 36
EP.keywords = ["하얀 집", "몰래", "펑!", "파란 연기", "순간이동", "경호원", "성당", "파란 피부", "뾰족한 꼬리", "노란 눈",
               "나이트크롤러", "머릿속", "마음대로"]

# 컷별 출력 시각 (문장 안 쉼은 잘라 내고, 컷 사이는 0.1초)
OUTS = []
for rngs, ko, en in SEGS:
    seg = sum(b - a for a, b in rngs)
    OUTS.append([round(0.0, 3), round(seg, 3), rngs, ko, en])
t = 0.0
for o in OUTS:
    o[0] = round(t, 3); o[1] = round(t + (o[1] - 0.0), 3); t = o[1] + GAP
DUR = round(OUTS[-1][1] + TAIL, 3)
EP.dur = DUR
for c, o in zip(EP.cuts, OUTS):
    c["a"], c["b"] = o[0], o[1]
    c["s"] = [[1, o[0], o[1], o[3], "reviewer"]]
EP.frames = {5: [(None, 1.4, 128, 60)]}          # 5번 컷(꼬리·눈 설명)은 그를 1.4배로 당겨 본다

def src_time(t):
    for i, (o0, o1, rngs, *_) in enumerate(OUTS):
        if t < o1: return t, i
        if i + 1 < len(OUTS) and t < OUTS[i + 1][0]: return OUTS[i + 1][0], i + 1
    return OUTS[-1][1] - 0.02, len(OUTS) - 1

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

def badge_img(text):
    f = F(34, "NanumGothic-ExtraBold.ttf"); tw = f.getlength(text)
    im = Image.new("RGBA", (int(tw) + 34, 46), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((1, 1, im.width - 2, 44), 22, fill="#D21F2E", outline="#FFFFFF", width=2)
    d.text((im.width / 2, 23), text, font=f, fill="#FFFFFF", anchor="mm")
    return im

OV = {}
def ov():
    if OV: return OV
    lg = H.logo(); OV["logo"] = lg.resize((round(lg.width * LOGO_SCALE), round(lg.height * LOGO_SCALE)), Image.LANCZOS)
    OV["logo_xy"] = (W - OV["logo"].width - LOGO_MARGIN, LOGO_Y)
    OV["badge"] = badge_img(BADGE); OV["badge_xy"] = (LOGO_MARGIN, LOGO_Y + 6)
    OV["subs"] = [EP.short_sub(s[1]) for s in SEGS]; OV["en_subs"] = [en_line_block(s[2], EN_SUB_SIZE) for s in SEGS]
    OV["title"] = fit_block(TITLE); OV["title_y"] = LOGO_Y + OV["logo"].height + 16; OV["title_min"] = OV["title_y"]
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
    fr.alpha_composite(o["badge"], o["badge_xy"])
    hy = round(max(o["title_y"] - (1 - min(1, t / 0.4)) ** 3 * 60, o["title_min"]))
    fr.alpha_composite(o["title"], (0, hy))
    eh = hy + o["title"].getbbox()[3] + 8
    fr.alpha_composite(o["en_hook"], ((W - o["en_hook"].width) // 2, eh))
    BOXES.update(logo=(LOGO_Y, LOGO_Y + o["logo"].height), badge=(o["badge_xy"][1], o["badge_xy"][1] + o["badge"].height),
                 title=(hy + o["title"].getbbox()[1], hy + o["title"].getbbox()[3]),
                 en_hook=(eh, eh + o["en_hook"].height), art=(ART_Y, ART_Y + ART_H), ko_sub=(sy, sy + im.height), en_sub=(ey, ey + en.height))
    return fr.convert("RGB")

def cut_sfx():
    ev = []
    for i, (o0, o1, *_) in enumerate(OUTS):
        for k, kind in EP.specs[i]["sfx"]:
            ev.append((o0 + k * (o1 - o0), kind))
    return ev

# ---------------------------------------------------------------- 소리: 나레이션은 원본 구간을 이어 붙이고, 밤프 소리는 여기서 만든다
def bamf_sound(n):
    """펑! — 낮은 타격 + 짧은 보라 연기 바람 (0.35초)"""
    t = np.arange(int(SR * 0.35)) / SR
    f = 70 + (300 - 70) * np.exp(-t * 16)
    thump = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 8) * 0.9
    rng = np.random.default_rng(7); noise = rng.standard_normal(len(t))
    acc = 0.0; lp = np.empty_like(noise)
    for i, v in enumerate(noise): acc += 0.12 * (v - acc); lp[i] = acc
    return (thump + lp * np.exp(-t * 11) * 1.4)[:n]

def audio(path):
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", EP.voice, "-ac", "1", "-ar", str(SR), tmp], check=True)
    with wave.open(tmp) as w: v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    os.remove(tmp); n = int(DUR * SR); voice = np.zeros(n); fd = int(0.008 * SR)
    for o0, o1, rngs, *_ in OUTS:
        seg = np.concatenate([v[int(a * SR): int(b * SR)] for a, b in rngs]).copy()
        seg[:fd] *= np.linspace(0, 1, fd); seg[-fd:] *= np.linspace(1, 0, fd)
        i = int(o0 * SR); voice[i:i + len(seg)] = seg[: n - i]
    voice = voice / np.max(np.abs(v)) * 0.9
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-stream_loop", "-1", "-i", A.BGM, "-ac", "1", "-ar", str(SR), "-t", f"{DUR:.3f}", tmp], check=True)
    with wave.open(tmp) as w: bgm = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    os.remove(tmp); bgm = np.pad(bgm, (0, max(0, n - len(bgm))))[:n]
    sfx = np.zeros(n)
    for t0, kind in cut_sfx():
        s = bamf_sound(n) if kind == "bamf" else A.SFX[kind][0]() * A.SFX[kind][1]
        s = s * (0.55 if kind == "bamf" else 0.45); i = int(t0 * SR); sfx[i:i + len(s)] += s[: max(0, n - i)]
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
        for o0, o1, rngs, ko, en in OUTS:
            print(f"{o0:6.2f}~{o1:6.2f}  ({o1-o0:5.2f}s)  src " + " + ".join(f"{x:.2f}~{y:.2f}" for x, y in rngs))
            print(f"            {ko}  |  {en}")
        print("DUR", DUR, "gap", GAP, "tail", TAIL); sys.exit()
    if "--safe" in a: print(safe_check()); sys.exit()
    if "--frames" in a:
        os.makedirs(od, exist_ok=True)
        for t in a[a.index("--frames") + 1:]: frame(float(t)).save(os.path.join(od, f"nc_{t}.png"))
        sys.exit()
    if "--sheet34" in a:
        ts = [0.5, 3.5, 6.0, 9.8, 12.0, 16.5, 20.0, 22.2, 25.5, 28.6]; cells = []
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
