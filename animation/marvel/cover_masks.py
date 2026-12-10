"""마블 커버용 히어로 마스크 6장 (한 장씩, 1080x1080) — 엉뚱한 동화극장 픽셀 그림체.
평면 마스크(그림자 없음) + 배경에 "엉뚱한 동화극장" 글씨를 워터마크처럼 반복. 90x90 작은 판에 그리고 12배 NEAREST 로 키운다.
색은 xmen.px.js 팔레트, 외곽선은 스프라이트와 같은 진한 남보라(k).
    python3 animation/marvel/cover_masks.py   → animation/marvel/out/covers/cover_01_ironman.png … + 미리보기 cover_sheet.png
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

N, SC = 90, 12
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "covers")
P = {"k": "#1b1630", "s": "#f2c79a", "S": "#d39a72", "y": "#f4c430", "Y": "#c8901c", "b": "#2f5fb8", "B": "#1d3c7a", "n": "#5c86d8",
     "r": "#e23a3a", "R": "#9e1f2a", "w": "#f4f0ff", "W": "#c9c3dc", "d": "#2b2b38", "D": "#4a4a5e", "h": "#5a3a22", "e": "#7a7a8a"}

def outline(im):
    """스프라이트처럼 1px 진한 외곽선 (그림 바깥쪽)."""
    a = np.asarray(im)[..., 3] > 0; o = np.zeros_like(a); pa = np.pad(a, 1)          # 가장자리에서 반대편으로 넘어가지 않게
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)): o |= pa[1 + dy:1 + dy + a.shape[0], 1 + dx:1 + dx + a.shape[1]]
    o &= ~a; arr = np.asarray(im).copy(); arr[o] = (27, 22, 48, 255); return Image.fromarray(arr)

FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts", "NanumGothic-ExtraBold.ttf")
WM = 540                                                           # 워터마크는 540 판에 그리고 2배 NEAREST → 픽셀 글씨

def watermark(bg):
    """'엉뚱한 동화극장' 을 줄마다 엇갈려 반복 (배경보다 한 톤 어둡게, 흑백 이진화로 픽셀감 유지)."""
    c = np.array(Image.new("RGB", (1, 1), bg)).reshape(3).astype(float)
    m = Image.new("L", (WM, WM), 0); d = ImageDraw.Draw(m); f = ImageFont.truetype(FONT, 24); txt = "엉뚱한 동화극장"
    tw = d.textlength(txt, font=f) + 40
    for r, y in enumerate(range(6, WM, 54)):
        x = -((r * tw / 2) % tw)
        while x < WM: d.text((x, y), txt, font=f, fill=255); x += tw
    a = np.asarray(m) > 110; arr = np.empty((WM, WM, 3), np.uint8); arr[:] = c.astype(np.uint8); arr[a] = (c * 0.89).astype(np.uint8)
    return Image.fromarray(arr).resize((N * SC, N * SC), Image.NEAREST)

def tile(bg, draw, name):
    fig = Image.new("RGBA", (N, N), (0, 0, 0, 0)); draw(ImageDraw.Draw(fig)); fig = outline(fig)
    im = watermark(bg); big = fig.resize((N * SC, N * SC), Image.NEAREST); im.paste(big, (0, 0), big)
    os.makedirs(OUT, exist_ok=True); p = os.path.join(OUT, name); im.save(p); return p, im

C = lambda k: P[k]
def ironman(d):
    d.polygon([(28, 22), (45, 14), (62, 22), (64, 44), (58, 62), (52, 70), (38, 70), (32, 62), (26, 44)], fill=C("Y"))      # 붉은 투구 테두리 대신 금빛 그늘
    d.polygon([(31, 25), (45, 18), (59, 25), (60, 44), (55, 60), (50, 66), (40, 66), (35, 60), (30, 44)], fill=C("y"))
    d.polygon([(33, 38), (43, 41), (43, 44), (34, 42)], fill=C("w")); d.polygon([(57, 38), (47, 41), (47, 44), (56, 42)], fill=C("w"))   # 눈
    d.line([(40, 58), (50, 58)], fill=C("Y")); d.line([(36, 48), (39, 56)], fill=C("Y")); d.line([(54, 48), (51, 56)], fill=C("Y"))   # 입·볼 줄
    d.line([(45, 19), (45, 34)], fill=C("Y"))
def spider(d):
    d.polygon([(18, 34), (40, 44), (38, 58), (26, 56)], fill=C("k")); d.polygon([(22, 38), (37, 46), (35, 55), (27, 53)], fill=C("w"))
    d.polygon([(72, 34), (50, 44), (52, 58), (64, 56)], fill=C("k")); d.polygon([(68, 38), (53, 46), (55, 55), (63, 53)], fill=C("w"))
def cyclops(d):
    d.polygon([(30, 18), (60, 18), (64, 30), (64, 40), (26, 40), (26, 30)], fill=C("B"))         # 파란 머리 덮개
    d.polygon([(26, 40), (64, 40), (64, 60), (56, 70), (34, 70), (26, 60)], fill=C("s"))
    d.line([(36, 63), (54, 63)], fill=C("S"))
    d.rectangle((22, 34, 68, 44), fill=C("y")); d.rectangle((26, 38, 64, 40), fill=C("r"))         # 노란 바이저 + 붉은 빛
def wolverine(d):
    d.polygon([(30, 30), (22, 8), (38, 24)], fill=C("d")); d.polygon([(60, 30), (68, 8), (52, 24)], fill=C("d"))   # 검은 귀 뿔
    d.polygon([(30, 22), (60, 22), (64, 34), (64, 48), (26, 48), (26, 34)], fill=C("y"))
    d.polygon([(28, 36), (62, 36), (58, 44), (32, 44)], fill=C("d")); d.polygon([(32, 38), (42, 40), (41, 42), (33, 41)], fill=C("w")); d.polygon([(58, 38), (48, 40), (49, 42), (57, 41)], fill=C("w"))
    d.polygon([(26, 48), (64, 48), (62, 62), (54, 70), (36, 70), (28, 62)], fill=C("s"))
    d.polygon([(26, 46), (32, 46), (32, 60), (28, 58)], fill=C("h")); d.polygon([(64, 46), (58, 46), (58, 60), (62, 58)], fill=C("h"))   # 구레나룻
    d.line([(39, 62), (51, 62)], fill=C("S"))
def captain(d):
    d.polygon([(28, 26), (45, 16), (62, 26), (64, 46), (26, 46)], fill=C("b"))
    d.polygon([(26, 46), (64, 46), (62, 62), (54, 70), (36, 70), (28, 62)], fill=C("s"))
    d.polygon([(26, 30), (16, 24), (20, 34), (26, 38)], fill=C("w")); d.polygon([(64, 30), (74, 24), (70, 34), (64, 38)], fill=C("w"))   # 날개
    d.polygon([(41, 32), (45, 22), (49, 32)], fill=C("w")); d.polygon([(43, 32), (45, 27), (47, 32)], fill=C("b")); d.line([(42, 29), (48, 29)], fill=C("w"))   # A
    d.rectangle((33, 38, 40, 41), fill=C("k")); d.rectangle((50, 38, 57, 41), fill=C("k"))
    for r, col in ((14, "r"), (11, "w"), (8, "r"), (5, "b")): d.ellipse((45 - r, 66 - r, 45 + r, 66 + r), fill=C(col))   # 입을 가린 방패
    d.polygon([(45, 62), (46, 65), (49, 65), (46, 67), (47, 70), (45, 68), (43, 70), (44, 67), (41, 65), (44, 65)], fill=C("w"))
def deadpool(d):
    d.ellipse((24, 20, 66, 70), fill=C("r")); d.line([(45, 21), (45, 32)], fill=C("R"))
    d.ellipse((27, 34, 44, 54), fill=C("k")); d.ellipse((46, 34, 63, 54), fill=C("k"))
    d.polygon([(31, 41), (41, 44), (40, 47), (32, 46)], fill=C("w")); d.polygon([(59, 41), (49, 44), (50, 47), (58, 46)], fill=C("w"))
def nightcrawler(d):
    sk, sh, hr = "#4a5fc0", "#33449a", "#1a2050"
    d.polygon([(28, 40), (16, 30), (22, 46), (28, 52)], fill=sh); d.polygon([(62, 40), (74, 30), (68, 46), (62, 52)], fill=sh)   # 뾰족한 귀
    d.polygon([(28, 30), (45, 20), (62, 30), (64, 46), (62, 62), (54, 70), (36, 70), (28, 62), (26, 46)], fill=sk)        # 파란 얼굴
    d.polygon([(26, 32), (32, 18), (45, 12), (58, 18), (64, 32), (56, 26), (45, 36), (34, 26)], fill=hr)                  # 앞머리 (가운데 뾰족)
    d.polygon([(32, 41), (42, 44), (41, 47), (33, 46)], fill="#f6e04a"); d.polygon([(58, 41), (48, 44), (49, 47), (57, 46)], fill="#f6e04a")   # 노란 눈
    d.line([(38, 61), (52, 61)], fill=sh); d.point([(41, 62), (49, 62)], fill=C("w"))                                     # 입 + 작은 송곳니
    d.line([(36, 50), (38, 56)], fill=sh); d.line([(54, 50), (52, 56)], fill=sh)

TILES = [("#c0283c", ironman, "cover_01_ironman.png"), ("#2f5fb8", captain, "cover_02_captain.png"), ("#8a8f9c", wolverine, "cover_03_wolverine.png"),
         ("#2f5a64", deadpool, "cover_04_deadpool.png"), ("#c0283c", spider, "cover_05_spiderman.png"), ("#3f8cc8", cyclops, "cover_06_cyclops.png"),
         ("#8a2f4a", nightcrawler, "cover_07_nightcrawler.png")]

if __name__ == "__main__":
    ims = []
    for bg, fn, name in TILES: p, im = tile(bg, fn, name); ims.append(im); print(p)
    cols = 4; sheet = Image.new("RGB", (cols * 360, -(-len(ims) // cols) * 360), "#202020")
    for i, im in enumerate(ims): sheet.paste(im.resize((360, 360), Image.NEAREST), ((i % cols) * 360, (i // cols) * 360))
    sheet.save(os.path.join(OUT, "cover_sheet.png")); print(os.path.join(OUT, "cover_sheet.png"))
