"""인스타 @spoon1tv_story '마블 예습' 릴스 커버 (1080x1920, 시리즈 통일 디자인).

- 에피소드 대표 캐릭터 얼굴 아이콘 1개 (cover_masks.py 의 깔끔한 픽셀 마스크) + 오른쪽 아래 45도 롱 섀도
- 배경은 에피소드별 시그니처 단색, 워터마크·패턴 없음
- 아이콘과 하단 2줄 텍스트는 3:4 프로필 크롭(y 240~1680) 안에만, 위·아래 240px 은 단색 + 그림자만 이어짐
    python3 animation/marvel/reels_covers.py          → out/reels_covers/marvel_reel_cover_01.png … + preview_grid.png
    python3 animation/marvel/reels_covers.py 1 2 3    → 해당 편만
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import cover_masks as M

W, H, SC = 1080, 1920, 12
GW, GH = W // SC, H // SC                       # 90 x 160 픽셀 판
CROP = (240, 1680)                              # 3:4 프로필 크롭
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out", "reels_covers")
FONTS = os.path.join(HERE, "..", "fonts")
ICON_Y = 22                                     # 90x90 마스크 판을 160 판 위에 얹는 세로 위치 (아이콘 ≈ y 360~1190)
TXT1_Y, TXT2_Y = 1436, 1504                     # 1줄 위끝, 2줄 위끝 (2줄 아래끝 ≤ 1620)
TXT2_MAX_W = 940

def captain_face(d):
    """커버용 캡틴: 방패로 입을 가리지 않은 정면 얼굴 (cover_masks.captain 의 방패 전 단계)."""
    C = M.C
    d.polygon([(28, 26), (45, 16), (62, 26), (64, 46), (26, 46)], fill=C("b"))
    d.polygon([(26, 46), (64, 46), (62, 62), (54, 70), (36, 70), (28, 62)], fill=C("s")); d.line([(38, 62), (52, 62)], fill=C("S"))
    d.polygon([(26, 30), (16, 24), (20, 34), (26, 38)], fill=C("w")); d.polygon([(64, 30), (74, 24), (70, 34), (64, 38)], fill=C("w"))   # 날개
    d.polygon([(41, 32), (45, 22), (49, 32)], fill=C("w")); d.polygon([(43, 32), (45, 27), (47, 32)], fill=C("b")); d.line([(42, 29), (48, 29)], fill=C("w"))   # A
    d.rectangle((33, 38, 40, 41), fill=C("k")); d.rectangle((50, 38, 57, 41), fill=C("k"))

# 편, 캐릭터, 배경색, 제목, 글자색   (4~15편은 시안 확정 후 채움)
EPS = {
    1: (M.wolverine,    "#46505e", "X-MEN",           "#fff4dc"),   # 다크 슬레이트
    2: (M.nightcrawler, "#4a2a7e", "X-MEN 2",         "#fff4dc"),   # 딥 퍼플
    3: (captain_face,      "#1c46a8", "CAPTAIN AMERICA", "#fff4dc"),   # 코발트 블루
}

def draw_icon(fn):
    fig = Image.new("RGBA", (M.N, M.N), (0, 0, 0, 0)); fn(ImageDraw.Draw(fig)); fig = M.outline(fig)
    big = Image.new("RGBA", (GW, GH), (0, 0, 0, 0)); big.paste(fig, (0, ICON_Y)); return big

def long_shadow(fig, bg):
    a = np.asarray(fig)[..., 3] > 0; sh = np.zeros_like(a)
    for i in range(1, max(GW, GH)):
        s = np.zeros_like(a); s[i:, i:] = a[:-i, :-i]; sh |= s
    c = np.array(Image.new("RGB", (1, 1), bg)).reshape(3).astype(float)
    arr = np.empty((GH, GW, 3), np.uint8); arr[:] = c.astype(np.uint8); arr[sh] = (c * 0.74).astype(np.uint8)
    return Image.fromarray(arr)

def fit_font(text, path, size, max_w):
    while True:
        f = ImageFont.truetype(path, size)
        if f.getlength(text) <= max_w or size <= 40: return f
        size -= 4

def make(ep):
    fn, bg, title, tc = EPS[ep]
    fig = draw_icon(fn); im = long_shadow(fig, bg); im.paste(fig, (0, 0), fig)
    im = im.resize((W, H), Image.NEAREST); d = ImageDraw.Draw(im)
    f1 = ImageFont.truetype(os.path.join(FONTS, "NanumGothic-ExtraBold.ttf"), 52)
    f2 = fit_font(title, os.path.join(FONTS, "BlackHanSans-Regular.ttf"), 120, TXT2_MAX_W)
    l1 = f"MARVEL 예습 #{ep:02d}"
    d.text((W / 2, TXT1_Y), l1, font=f1, fill=tc, anchor="mt")
    d.text((W / 2, TXT2_Y), title, font=f2, fill=tc, anchor="mt")
    os.makedirs(OUT, exist_ok=True); p = os.path.join(OUT, f"marvel_reel_cover_{ep:02d}.png"); im.save(p)
    # 안전 영역 검사: 배경·그림자 색이 아닌 픽셀(아이콘·텍스트)이 크롭 밖에 있으면 실패
    c = np.array(Image.new("RGB", (1, 1), bg)).reshape(3); arr = np.asarray(im).astype(int)
    plain = (np.abs(arr - c).sum(2) <= 3) | (np.abs(arr - (c * 0.74).astype(int)).sum(2) <= 3)
    ys = np.where(~plain.all(1))[0]; top, bot = int(ys.min()), int(ys.max())
    tb = d.textbbox((W / 2, TXT2_Y), title, font=f2, anchor="mt")
    ok = top >= CROP[0] and bot < CROP[1]
    print(f"{p}  content y {top}~{bot}  title bottom {tb[3]}  {'OK' if ok else 'OUT OF 3:4 CROP'}")
    return im

def preview(ims):
    """인스타 프로필 3열 그리드 (3:4 썸네일). 올린 순서대로면 최신(큰 번호)이 왼쪽 위."""
    tw, th, gap = 359, 479, 3
    row = sorted(ims.items(), reverse=True)
    rows = -(-len(row) // 3); sheet = Image.new("RGB", (3 * tw + 2 * gap, rows * th + (rows - 1) * gap + 70), "#ffffff")
    d = ImageDraw.Draw(sheet); d.text((16, 22), "@spoon1tv_story · 3:4 프로필 그리드 미리보기", font=ImageFont.truetype(os.path.join(FONTS, "NanumGothic-ExtraBold.ttf"), 26), fill="#222")
    for i, (ep, im) in enumerate(row):
        t = im.crop((0, CROP[0], W, CROP[1])).resize((tw, th), Image.LANCZOS)
        sheet.paste(t, ((i % 3) * (tw + gap), 70 + (i // 3) * (th + gap)))
    p = os.path.join(OUT, "preview_grid.png"); sheet.save(p); print(p)

if __name__ == "__main__":
    eps = [int(a) for a in sys.argv[1:]] or sorted(EPS)
    preview({ep: make(ep) for ep in eps})
