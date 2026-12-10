"""마블 예습 2편(나이트크롤러 판) 릴스 커버 포스터 — 1080x1920, 0원 Python/PIL (images 내장 도구 안 씀).

    python3 animation/marvel/cover_02_nightcrawler.py

1편 커버(downloads/marvel01_reels_cover.png)와 같은 톤: 남색 별밤 바탕 · 오른쪽 위 '엉뚱한 동화극장' 배지 ·
왼쪽 위 빨간 '둠스데이 개봉 전 마블 예습' 배지 · 큰 제목 · 가운데 픽셀아트 장면 · 아래 노란 질문 한 줄.
이번 판은 나이트크롤러(파란 피부·노란 눈·뾰족 꼬리·보라 순간이동 연기)가 주인공.
모든 글자·그림은 3:4 피드 크롭(y 240~1680) 안에 둔다.
"""
import os, math, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SPR = os.path.join(HERE, "out", "sprites")
FONTS = os.path.join(os.path.dirname(HERE), "fonts")
OUT = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", "downloads", "marvel02_reels_cover.png"))
W, H = 1080, 1920
CROP = (240, 1680)
YEL, CY, RED = "#FFE033", "#7FD0FF", "#FF4B4B"

def F(sz, name="BlackHanSans-Regular.ttf"): return ImageFont.truetype(os.path.join(FONTS, name), sz)

def spr(name, scale, flip=False):
    im = Image.open(os.path.join(SPR, name + ".png")).convert("RGBA")
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.NEAREST)
    return im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im

def star_field(d, n=190, seed=7):
    rnd = __import__("random").Random(seed)
    for _ in range(n):
        x, y = rnd.randrange(0, W), rnd.randrange(CROP[0] - 40, CROP[1] + 40)
        r = rnd.choice([1, 1, 1, 2, 2, 3])
        col = rnd.choice(["#ffffff", "#cfd8ff", "#8fa4d8", "#ffe9a8"])
        d.ellipse((x, y, x + r, y + r), fill=col)

def glow(d, x, y, r, col, steps=6):
    """보라 연기: 여러 겹의 원 (픽셀 느낌으로 계단)"""
    for i in range(steps, 0, -1):
        rr = r * i / steps
        a = int(50 + 30 * (1 - i / steps))
        layer = Image.new("RGBA", (int(rr * 2) + 4, int(rr * 2) + 4), (0, 0, 0, 0))
        ImageDraw.Draw(layer).ellipse((2, 2, layer.width - 2, layer.height - 2), fill=col + f"{a:02x}")
        d._image.paste(layer, (int(x - rr), int(y - rr)), layer)

def badge(text, fg="#FFFFFF", bg="#D21F2E", size=34, pad=20, border="#FFFFFF"):
    f = F(size, "NanumGothic-ExtraBold.ttf"); tw = f.getlength(text)
    im = Image.new("RGBA", (int(tw) + pad * 2, size + 22), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((1, 1, im.width - 2, im.height - 2), (size + 20) // 2, fill=bg, outline=border, width=3)
    d.text((im.width / 2, im.height / 2 - 1), text, font=f, fill=fg, anchor="mm")
    return im

def studio_badge():
    f = F(38, "NanumGothic-ExtraBold.ttf"); text = "엉뚱한 동화극장"
    tw = f.getlength(text); w = int(tw) + 96
    im = Image.new("RGBA", (w, 62), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((2, 2, w - 3, 60), 30, fill="#2a1c56", outline="#f4c430", width=4)
    d.text((w / 2 + 14, 31), text, font=f, fill="#ffffff", anchor="mm")
    d.text((27, 28), "★", font=F(34), fill="#f4c430", anchor="mm")
    return im

def main():
    im = Image.new("RGB", (W, H), "#080c1e"); d = ImageDraw.Draw(im)
    # 위아래로 살짝 밝아지는 남색 (3:4 크롭 밖은 더 어둡게)
    for y in range(H):
        t = min(1.0, max(0.0, (y - 120) / 900))
        c = (int(8 + 16 * t), int(12 + 20 * t), int(30 + 40 * t)) if y < 1250 else (int(24 - 12 * (y - 1250) / 670), int(32 - 16 * (y - 1250) / 670), int(70 - 40 * (y - 1250) / 670))
        d.line((0, y, W, y), fill=c)
    star_field(d)

    # ---- 배지
    im.paste(badge("둠스데이 개봉 전 · 마블 예습 #2", size=33), (60, CROP[0] + 24), badge("둠스데이 개봉 전 · 마블 예습 #2", size=33))
    sb = studio_badge(); im.paste(sb, (W - sb.width - 60, CROP[0] + 20), sb)

    # ---- 제목
    d.text((W / 2, CROP[0] + 150), "백악관을 뚫은", font=F(80), fill="#FFFFFF", anchor="mm", stroke_width=8, stroke_fill="#000000")
    d.text((W / 2, CROP[0] + 262), "순간이동", font=F(150), fill=CY, anchor="mm", stroke_width=12, stroke_fill="#000000")
    d.text((W / 2 - 30, CROP[0] + 396), "돌연변이", font=F(150), fill="#FFFFFF", anchor="mm", stroke_width=12, stroke_fill="#000000")
    d.text((W / 2 + 300, CROP[0] + 396), "?", font=F(150), fill=RED, anchor="mm", stroke_width=12, stroke_fill="#000000")

    # ---- 장면: 밤의 백악관 + 보라 연기 + 나이트크롤러
    scene_y = 700
    bg = spr("bg_wh_lawn", 5.6)                     # 192x108 → 1075x605
    scene = Image.new("RGBA", (1080, 620), (0, 0, 0, 0))
    scene.paste(bg.crop((0, 0, 1075, 605)), (2, 10))
    sd = ImageDraw.Draw(scene)
    # 연기 두 덩어리 (나타난 자리) — 크기가 다른 원들을 겹쳐 구름처럼
    import random
    rnd = random.Random(11)
    def puff(cx, cy, r):
        for k in range(8):                                  # 바깥 구름 (중간 보라)
            rr = r * (0.55 + 0.5 * rnd.random())
            ox, oy = rnd.randint(-int(r * 0.45), int(r * 0.45)), rnd.randint(-int(r * 0.3), int(r * 0.3))
            lay = Image.new("RGBA", (int(rr * 2) + 4, int(rr * 2) + 4), (0, 0, 0, 0))
            ImageDraw.Draw(lay).ellipse((2, 2, lay.width - 2, lay.height - 2), fill="#8c5ad8" + f"{70:02x}")
            scene.alpha_composite(lay, (int(cx + ox - rr), int(cy + oy - rr)))
        for k in range(5):                                  # 밝은 속 (연보라)
            rr = r * (0.25 + 0.22 * rnd.random())
            ox, oy = rnd.randint(-int(r * 0.3), int(r * 0.3)), rnd.randint(-int(r * 0.25), int(r * 0.25))
            lay = Image.new("RGBA", (int(rr * 2) + 4, int(rr * 2) + 4), (0, 0, 0, 0))
            ImageDraw.Draw(lay).ellipse((2, 2, lay.width - 2, lay.height - 2), fill="#c9a6ff" + f"{55:02x}")
            scene.alpha_composite(lay, (int(cx + ox - rr), int(cy + oy - rr)))
    puff(300, 476, 140); puff(766, 452, 112)
    nc = spr("nc_s", 7.2)                            # 50x50 → 360x360
    scene.alpha_composite(nc, (330, 250))
    nc2 = spr("nc_wow", 4.0, flip=True)              # 뒤쪽에 작게 (순간이동 직후)
    scene.alpha_composite(nc2, (700, 300))
    # 바닥 그림자
    sd.ellipse((360, 596, 690, 620), fill="#0c1020")
    im.paste(scene, (0, scene_y), scene)

    # ---- 아래 질문 + 정보
    d.text((W / 2, 1430), "정체가 누구길래?", font=F(96), fill=YEL, anchor="mm", stroke_width=10, stroke_fill="#000000")
    d.text((W / 2, 1520), "어벤져스: 둠스데이 개봉 전, X-Men 2 예습", font=F(40, "NanumGothic-ExtraBold.ttf"), fill="#E8ECF6", anchor="mm", stroke_width=5, stroke_fill="#000000")
    d.text((W / 2, 1580), "파란 피부 · 뾰족한 꼬리 · 노란 눈", font=F(40, "NanumGothic-ExtraBold.ttf"), fill="#B9C4E0", anchor="mm", stroke_width=5, stroke_fill="#000000")

    # ---- 3:4 안내선(확인용 파일만)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    im.save(OUT)
    chk = im.copy(); dd = ImageDraw.Draw(chk)
    for y in CROP: dd.line((0, y, W, y), fill="#00FFFF", width=6)
    chk.save(OUT.replace(".png", "_3x4check.png"))
    print(OUT)

if __name__ == "__main__":
    main()
