"""마블 커버용 히어로 마스크 6장 (한 장씩, 1080x1080) — 엉뚱한 동화극장 픽셀 그림체.
평면 마스크(그림자 없음) + 히어로마다 배경 도트 무늬 · 장난스러운 표정 · 소품 하나 (동화극장 액자 테두리). 90x90 작은 판에 그리고 12배 NEAREST 로 키운다.
색은 xmen.px.js 팔레트, 외곽선은 스프라이트와 같은 진한 남보라(k).
    python3 animation/marvel/cover_masks.py   → animation/marvel/out/covers/cover_01_ironman.png … + 미리보기 cover_sheet.png
"""
import os
import numpy as np
from PIL import Image, ImageDraw

N, SC = 90, 12
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "covers")
P = {"k": "#1b1630", "s": "#f2c79a", "S": "#d39a72", "y": "#f4c430", "Y": "#c8901c", "b": "#2f5fb8", "B": "#1d3c7a", "n": "#5c86d8",
     "r": "#e23a3a", "R": "#9e1f2a", "w": "#f4f0ff", "W": "#c9c3dc", "d": "#2b2b38", "D": "#4a4a5e", "h": "#5a3a22", "e": "#7a7a8a"}

def outline(im):
    """스프라이트처럼 1px 진한 외곽선 (그림 바깥쪽)."""
    a = np.asarray(im)[..., 3] > 0; o = np.zeros_like(a)
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)): o |= np.roll(np.roll(a, dy, 0), dx, 1)
    o &= ~a; arr = np.asarray(im).copy(); arr[o] = (27, 22, 48, 255); return Image.fromarray(arr)

def tile(bg, draw, name, pattern=None, extra=None):
    """그림자 없이: 배경(한 톤 어두운 도트 무늬) → 마스크(외곽선) → 장난스러운 소품."""
    c = np.array(Image.new("RGB", (1, 1), bg)).reshape(3).astype(float)
    base = Image.new("RGB", (N, N), bg); bd = ImageDraw.Draw(base); dark = tuple((c * 0.84).astype(int)); light = tuple(np.minimum(255, c * 1.18 + 12).astype(int))
    if pattern: pattern(bd, dark)
    bd.rectangle((2, 2, N - 3, N - 3), outline=light)                            # 동화극장 액자 테두리 (안쪽 1줄)
    for x, y in ((5, 5), (N - 6, 5), (5, N - 6), (N - 6, N - 6)): bd.point([(x, y), (x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)], fill=light)   # 네 귀퉁이 별
    fig = Image.new("RGBA", (N, N), (0, 0, 0, 0)); fd = ImageDraw.Draw(fig); draw(fd)
    if extra: extra(fd)
    fig = outline(fig); base.paste(fig, (0, 0), fig)
    im = base.resize((N * SC, N * SC), Image.NEAREST); os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, name); im.save(p); return p, im

C = lambda k: P[k]
def ironman(d):
    d.polygon([(28, 22), (45, 14), (62, 22), (64, 44), (58, 62), (52, 70), (38, 70), (32, 62), (26, 44)], fill=C("Y"))      # 붉은 투구 테두리 대신 금빛 그늘
    d.polygon([(31, 25), (45, 18), (59, 25), (60, 44), (55, 60), (50, 66), (40, 66), (35, 60), (30, 44)], fill=C("y"))
    d.polygon([(33, 38), (43, 41), (43, 44), (34, 42)], fill=C("w")); d.polygon([(57, 38), (47, 41), (47, 44), (56, 42)], fill=C("w"))   # 눈
    d.line([(40, 57), (42, 59), (48, 59), (50, 57)], fill=C("Y")); d.line([(36, 48), (39, 56)], fill=C("Y")); d.line([(54, 48), (51, 56)], fill=C("Y"))   # 입·볼 줄
    d.line([(45, 19), (45, 34)], fill=C("Y"))
def spider(d):
    d.polygon([(18, 34), (40, 44), (38, 58), (26, 56)], fill=C("k")); d.polygon([(22, 38), (37, 46), (35, 55), (27, 53)], fill=C("w"))
    d.polygon([(72, 34), (50, 44), (52, 58), (64, 56)], fill=C("k")); d.polygon([(68, 38), (53, 46), (55, 55), (63, 53)], fill=C("w"))
def cyclops(d):
    d.polygon([(30, 18), (60, 18), (64, 30), (64, 40), (26, 40), (26, 30)], fill=C("B"))         # 파란 머리 덮개
    d.polygon([(26, 40), (64, 40), (64, 60), (56, 70), (34, 70), (26, 60)], fill=C("s"))
    d.line([(38, 62), (45, 65), (52, 62)], fill=C("S"))
    d.rectangle((22, 34, 68, 44), fill=C("y")); d.rectangle((26, 38, 64, 40), fill=C("r"))         # 노란 바이저 + 붉은 빛
def wolverine(d):
    d.polygon([(30, 30), (22, 8), (38, 24)], fill=C("d")); d.polygon([(60, 30), (68, 8), (52, 24)], fill=C("d"))   # 검은 귀 뿔
    d.polygon([(30, 22), (60, 22), (64, 34), (64, 48), (26, 48), (26, 34)], fill=C("y"))
    d.polygon([(28, 36), (62, 36), (58, 44), (32, 44)], fill=C("d")); d.polygon([(32, 38), (42, 40), (41, 42), (33, 41)], fill=C("w")); d.polygon([(58, 38), (48, 40), (49, 42), (57, 41)], fill=C("w"))
    d.polygon([(26, 48), (64, 48), (62, 62), (54, 70), (36, 70), (28, 62)], fill=C("s"))
    d.polygon([(26, 46), (32, 46), (32, 60), (28, 58)], fill=C("h")); d.polygon([(64, 46), (58, 46), (58, 60), (62, 58)], fill=C("h"))   # 구레나룻
    d.line([(39, 63), (45, 61), (51, 63)], fill=C("S"))                        # 뚱한 울버린
def captain(d):
    d.polygon([(28, 26), (45, 16), (62, 26), (64, 46), (26, 46)], fill=C("b"))
    d.polygon([(26, 46), (64, 46), (62, 62), (54, 70), (36, 70), (28, 62)], fill=C("s")); d.line([(38, 62), (52, 62)], fill=C("S"))
    d.polygon([(26, 30), (16, 24), (20, 34), (26, 38)], fill=C("w")); d.polygon([(64, 30), (74, 24), (70, 34), (64, 38)], fill=C("w"))   # 날개
    d.polygon([(41, 32), (45, 22), (49, 32)], fill=C("w")); d.polygon([(43, 32), (45, 27), (47, 32)], fill=C("b")); d.line([(42, 29), (48, 29)], fill=C("w"))   # A
    d.rectangle((33, 38, 40, 41), fill=C("k")); d.rectangle((50, 39, 57, 40), fill=C("k")); d.line([(39, 61), (45, 64), (51, 61)], fill=C("S"))   # 윙크 + 씩 웃음
def deadpool(d):
    d.ellipse((24, 20, 66, 70), fill=C("r")); d.line([(45, 21), (45, 32)], fill=C("R"))
    d.ellipse((27, 34, 44, 54), fill=C("k")); d.ellipse((46, 34, 63, 54), fill=C("k"))
    d.polygon([(31, 41), (41, 44), (40, 47), (32, 46)], fill=C("w")); d.line([(49, 46), (53, 42), (58, 46)], fill=C("w"), width=2)   # 데드풀 윙크

# ---- 배경 도트 무늬 (한 톤 어둡게)
def pat_reactor(d, col):
    for y in range(10, N - 6, 16):
        for x in range(10 + (y // 16 % 2) * 8, N - 6, 16): d.ellipse((x - 2, y - 2, x + 2, y + 2), outline=col)
def pat_star(d, col):
    for y in range(9, N - 6, 14):
        for x in range(9 + (y // 14 % 2) * 7, N - 6, 14): d.point([(x, y - 1), (x - 1, y), (x, y), (x + 1, y), (x - 1, y + 1), (x + 1, y + 1)], fill=col)
def pat_claw(d, col):
    for y0 in range(6, N, 26):
        for x0 in range(4 + (y0 // 26 % 2) * 13, N, 26):
            for k in range(3): d.line([(x0 + k * 3, y0), (x0 + k * 3 + 6, y0 + 8)], fill=col)
def pat_heart(d, col):
    for y in range(9, N - 6, 13):
        for x in range(9 + (y // 13 % 2) * 6, N - 6, 13): d.point([(x - 1, y), (x + 1, y), (x - 2, y + 1), (x, y + 1), (x + 2, y + 1), (x - 1, y + 2), (x, y + 2), (x + 1, y + 2), (x, y + 3)], fill=col)
def pat_web(d, col):
    cx, cy = 0, 0
    for k in range(8): a = k * np.pi / 14; d.line([(cx, cy), (cx + np.cos(a) * 140, cy + np.sin(a) * 140)], fill=col)
    for r in range(14, 130, 14): d.arc((cx - r, cy - r, cx + r, cy + r), 0, 90, fill=col)
def pat_beam(d, col):
    for x in range(-N, N, 12): d.line([(x, N), (x + N, 0)], fill=col)

# ---- 장난스러운 소품 (마스크 위)
def ex_ironman(d):                       # 가슴 아크 원자로가 반짝
    d.ellipse((40, 73, 50, 83), fill=C("e")); d.ellipse((42, 75, 48, 81), fill="#9fe7ff"); d.point((44, 77), fill=C("w"))
    d.line([(53, 74), (57, 70)], fill="#9fe7ff"); d.line([(55, 78), (60, 78)], fill="#9fe7ff")
def ex_captain(d):                       # 아래에서 빼꼼 나온 방패
    for r, col in ((13, "r"), (10, "w"), (7, "r"), (4, "b")): d.pieslice((62 - r, 84 - r, 62 + r, 84 + r), 180, 360, fill=C(col))
    d.point([(62, 79), (61, 80), (62, 80), (63, 80)], fill=C("w"))
def ex_wolverine(d):                     # 머리 위 김 (뚱해서)
    for k, (x, y) in enumerate(((40, 7), (46, 4), (52, 7))): d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=C("W"))
def ex_deadpool(d):                      # 12편 생일 고깔모자 + 하트
    d.polygon([(41, 22), (59, 25), (56, 4)], fill="#8c5ad8")                   # 머리 위에 얹힌 고깔
    d.line([(45, 17), (57, 19)], fill=C("y")); d.line([(50, 10), (56, 12)], fill=C("y")); d.rectangle((55, 2, 57, 4), fill=C("w"))
    d.point([(20, 66), (22, 66), (19, 67), (21, 67), (23, 67), (20, 68), (21, 68), (22, 68), (21, 69)], fill=C("r"))
def ex_spider(d):                        # 줄에 매달린 꼬마 거미
    d.line([(45, 1), (45, 72)], fill=C("w")); d.ellipse((43, 72, 47, 77), fill=C("k")); d.point([(44, 74), (46, 74)], fill=C("w"))
    for sx in (-1, 1):                    # 다리 2쌍, 관절 꺾어서 또렷하게
        d.line([(45 + sx * 2, 73), (45 + sx * 5, 71), (45 + sx * 7, 73)], fill=C("k")); d.line([(45 + sx * 2, 76), (45 + sx * 5, 77), (45 + sx * 7, 80)], fill=C("k"))
def ex_cyclops(d):                       # 바이저 반짝 + 작은 빛줄기
    d.point([(60, 36), (59, 37), (61, 37), (60, 38)], fill=C("w")); d.line([(68, 39), (84, 39)], fill=C("r")); d.line([(70, 41), (80, 41)], fill="#ff8f8f")

TILES = [("#c0283c", ironman, "cover_01_ironman.png", pat_reactor, ex_ironman), ("#2f5fb8", captain, "cover_02_captain.png", pat_star, ex_captain),
         ("#8a8f9c", wolverine, "cover_03_wolverine.png", pat_claw, ex_wolverine), ("#2f5a64", deadpool, "cover_04_deadpool.png", pat_heart, ex_deadpool),
         ("#c0283c", spider, "cover_05_spiderman.png", pat_web, ex_spider), ("#3f8cc8", cyclops, "cover_06_cyclops.png", pat_beam, ex_cyclops)]

if __name__ == "__main__":
    ims = []
    for bg, fn, name, pat, ex in TILES: p, im = tile(bg, fn, name, pat, ex); ims.append(im); print(p)
    sheet = Image.new("RGB", (3 * 360, 2 * 360))
    for i, im in enumerate(ims): sheet.paste(im.resize((360, 360), Image.NEAREST), ((i % 3) * 360, (i // 3) * 360))
    sheet.save(os.path.join(OUT, "cover_sheet.png")); print(os.path.join(OUT, "cover_sheet.png"))
