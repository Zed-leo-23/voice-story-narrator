"""Put the title on a picture and save a YouTube thumbnail (1280x720 JPG, under 2 MB).

python3 youtube/make_thumbnail.py <picture> <out.jpg> --no 1 \
    --small "호랑이보다" --big "무서운 곶감" --accent "곶감" [--side right]

The picture is cropped to 16:9 (centered). The title goes on the side given
(default right), in black with a thick white outline; the --accent word is orange.
"""
import argparse
import glob
import os

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1280, 720
ORANGE = (232, 113, 26)
BLACK = (25, 20, 15)
WHITE = (255, 255, 255)


def font(size):
    for pattern in ("/usr/share/fonts/truetype/nanum/NanumSquareRoundEB.ttf",
                    "/usr/share/fonts/truetype/nanum/NanumSquareRoundB.ttf",
                    "/usr/share/fonts/**/NanumSquareRound*B*.ttf",
                    "/usr/share/fonts/**/*Nanum*Bold*.ttf",
                    os.path.expanduser("~/Library/Fonts/*Nanum*.ttf"),
                    "/Library/Fonts/*Nanum*.ttf",
                    "C:/Windows/Fonts/malgunbd.ttf"):
        hits = sorted(glob.glob(pattern, recursive=True))
        if hits:
            return ImageFont.truetype(hits[0], size)
    raise SystemExit("한글 글꼴이 없어요. 나눔스퀘어라운드(또는 나눔고딕)를 설치해 주세요.")


def cover(img):
    img = img.convert("RGB")
    scale = max(W / img.width, H / img.height)
    img = img.resize((round(img.width * scale), round(img.height * scale)), Image.LANCZOS)
    left, top = (img.width - W) // 2, (img.height - H) // 2
    return img.crop((left, top, left + W, top + H))


def fit(text, max_w, size):
    while size > 30:
        f = font(size)
        if f.getlength(text) <= max_w:
            return f
        size -= 4
    return font(size)


def draw_line(draw, x_right, y, text, f, accent, stroke):
    """Right-aligned at x_right; the accent word in orange."""
    x = x_right - f.getlength(text)
    parts = text.split(accent) if accent and accent in text else [text]
    for i, part in enumerate(parts):
        for chunk, color in ((part, BLACK), (accent if i < len(parts) - 1 else "", ORANGE)):
            if chunk:
                draw.text((x, y), chunk, font=f, fill=color, stroke_width=stroke, stroke_fill=WHITE)
                x += f.getlength(chunk)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("picture")
    ap.add_argument("out")
    ap.add_argument("--no", default="")
    ap.add_argument("--small", default="")
    ap.add_argument("--big", required=True)
    ap.add_argument("--accent", default="")
    ap.add_argument("--side", choices=["right", "left"], default="right")
    a = ap.parse_args()

    img = cover(Image.open(a.picture))

    # soft light behind the title so it reads on any picture
    glow = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(glow)
    box = (W * 0.42, -60, W + 80, H * 0.62) if a.side == "right" else (-80, -60, W * 0.58, H * 0.62)
    gd.ellipse(box, fill=150)
    glow = glow.filter(ImageFilter.GaussianBlur(70))
    img = Image.composite(Image.new("RGB", (W, H), (255, 248, 236)), img, glow)

    draw = ImageDraw.Draw(img)
    margin = 48
    text_w = W * 0.56
    x_right = W - margin if a.side == "right" else margin + text_w

    y = 70
    if a.small:
        f = fit(a.small, text_w, 104)
        draw_line(draw, x_right, y, a.small, f, a.accent, 9)
        y += f.size + 26
    f = fit(a.big, text_w, 150)
    draw_line(draw, x_right, y, a.big, f, a.accent, 12)

    tag = f"엉뚱한 동화극장 #{a.no}" if a.no else "엉뚱한 동화극장"
    tf = font(38)
    tx = margin if a.side == "right" else W - margin - tf.getlength(tag) - 36
    tw = tf.getlength(tag)
    draw.rounded_rectangle((tx, 28, tx + tw + 36, 28 + 62), radius=31, fill=ORANGE)
    draw.text((tx + 18, 36), tag, font=tf, fill=WHITE)

    sf = font(36)
    spoon = "과학 한 스푼!"
    sw = sf.getlength(spoon)
    sx = W - margin - sw - 40 if a.side == "right" else margin
    sy = H - margin - 64
    draw.rounded_rectangle((sx, sy, sx + sw + 40, sy + 64), radius=32, fill=WHITE, outline=ORANGE, width=5)
    draw.text((sx + 20, sy + 12), spoon, font=sf, fill=ORANGE)

    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    q = 92
    while True:
        img.save(a.out, "JPEG", quality=q, optimize=True)
        if os.path.getsize(a.out) < 2_000_000 or q <= 60:
            break
        q -= 8
    print(a.out, os.path.getsize(a.out) // 1024, "KB")


if __name__ == "__main__":
    main()
