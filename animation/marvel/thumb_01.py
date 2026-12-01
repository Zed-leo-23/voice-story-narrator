"""1편 엑스맨 썸네일 (1280x720): 왼쪽 큰 울버린, 뒤에 프로페서 엑스 vs 매그니토, 오른쪽 큰 제목.
python3 animation/marvel/thumb_01.py <out.png>   (먼저 xmen.px.js 를 build 해서 out/anims/*.gif 가 있어야 함)"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "..", "fonts")
TW, TH = 1280, 720


def frame(name, i):
    g = Image.open(os.path.join(HERE, "out", "anims", name + ".gif"))
    g.seek(i)
    return g.convert("RGBA")


def big(img, s):
    return img.resize((img.width * s, img.height * s), Image.NEAREST)


# --- 배경: 128x72 픽셀 밤하늘 (10배 = 1280x720), 1·2편과 같은 색
bg = Image.new("RGBA", (128, 72), "#141024")
d = ImageDraw.Draw(bg)
for y, col in [(0, "#141024"), (18, "#1b1630"), (36, "#2a2240"), (52, "#3a3350")]:
    d.rectangle((0, y, 127, 71), fill=col)
for k in range(40):
    x, y = (k * 37 + 11) % 128, (k * 53 + 7) % 50
    if x > 52 and 11 < y < 48:                           # 제목 글씨 뒤는 비워 둔다 (글자 사이에 점이 안 보이게)
        continue
    d.point((x, y), fill="#f4f0ff" if k % 3 == 0 else "#7a7a8a")
d.rectangle((0, 64, 127, 71), fill="#3a3350"); d.line((0, 64, 127, 64), fill="#7a7a8a")
img = big(bg, 10)

# --- 뒤쪽: 프로페서 엑스(왼쪽) vs 매그니토(가운데) — 6배
prof = big(frame("professor", 2), 6)                     # 마음의 고리가 퍼지는 프레임
mag = big(frame("magneto", 2).transpose(Image.FLIP_LEFT_RIGHT), 6)   # 프로페서 쪽을 보게
img.alpha_composite(prof, (-36, 104))       # 배지 아래로
img.alpha_composite(mag, (318, 24))
# 둘 사이에 부딪히는 힘 (픽셀 번개, 6배 격자)
spark = Image.new("RGBA", (24, 20), (0, 0, 0, 0)); sd = ImageDraw.Draw(spark)
for (a, b, col) in [((2, 10), (8, 6), "#c9a6ff"), ((8, 6), (12, 12), "#ffffff"), ((12, 12), (17, 5), "#ffd27a"), ((17, 5), (22, 10), "#e23a3a")]:
    sd.line((*a, *b), fill=col, width=2)
img.alpha_composite(big(spark, 6), (232, 150))

# --- 앞쪽: 발톱 뽑은 울버린 상반신, 13배 (화면 높이의 약 70%)
w = Image.new("RGBA", (54, 38), (0, 0, 0, 0))
w.alpha_composite(frame("wolverine", 0).crop((0, 0, 30, 38)), (0, 0))   # 머리~가슴
wd = ImageDraw.Draw(w)                                   # 손등에서 길게 뽑은 쇠 발톱 세 개 (사이를 띄워 또렷하게)
for y in (29, 32, 35):
    wd.rectangle((24, y - 1, 51, y + 1), fill="#1b1630")              # 진한 테두리
for y in (29, 32, 35):
    wd.line((24, y, 49, y), fill="#c9c3dc"); wd.point((50, y), fill="#ffffff")   # 은빛 날, 하얀 끝
    wd.point((40, y), fill="#f4f0ff")                                  # 반짝
wd.rectangle((22, 28, 26, 37), fill="#1d3c7a")                         # 주먹(파란 장갑)
wd.rectangle((22, 28, 22, 37), fill="#1b1630")
W13 = big(w, 13)
img.alpha_composite(W13, (40, TH - W13.height + 8))

# --- 글씨
d = ImageDraw.Draw(img)
def F(name, size): return ImageFont.truetype(os.path.join(FONTS, name), size)

def outlined(xy, text, f, fill, anchor="ra"):
    d.text(xy, text, font=f, fill="#1b1630", stroke_width=22, stroke_fill="#1b1630", anchor=anchor)   # 진한 외곽선
    d.text(xy, text, font=f, fill=fill, stroke_width=12, stroke_fill="#ffffff", anchor=anchor)          # 흰 테두리
    return d.textbbox(xy, text, font=f, stroke_width=22, anchor=anchor)

RIGHT = 1236
t = outlined((RIGHT, 150), "엑스맨", F("BlackHanSans-Regular.ttf", 230), "#FFC21A")
sub = "둠스데이 보기 전 마블 예습 1편"
size = 76
while F("BlackHanSans-Regular.ttf", size).getlength(sub) > 690 and size > 30: size -= 2
f2 = F("BlackHanSans-Regular.ttf", size)
# 한 줄: '둠스데이 보기 전' 주황, '마블 예습 1편' 흰색
part1, part2 = "둠스데이 보기 전 ", "마블 예습 1편"
x0 = RIGHT - f2.getlength(sub); y2 = t[3] + 26
for txt, col in [(part1, "#FF7A1A"), (part2, "#FFE033")]:
    d.text((x0, y2), txt, font=f2, fill="#1b1630", stroke_width=14, stroke_fill="#1b1630")
    d.text((x0, y2), txt, font=f2, fill=col, stroke_width=7, stroke_fill="#ffffff")
    x0 += f2.getlength(txt)
sub_box = (RIGHT - f2.getlength(sub) - 14, y2 - 14, RIGHT + 14, y2 + size + 20)

# --- 배지 (곶감 썸네일과 같은 자리)
fb = F("NanumGothic-ExtraBold.ttf", 34)
lab = "엉뚱한 동화극장 #1"; lw = fb.getlength(lab)
d.rounded_rectangle((48, 34, 48 + lw + 44, 34 + 62), 31, fill="#EF7A2A")
d.text((48 + 22, 34 + 31), lab, font=fb, fill="#ffffff", anchor="lm")
fs = F("NanumGothic-ExtraBold.ttf", 32)
lab = "과학 한 스푼!"; lw = fs.getlength(lab)
bx1, by1 = TW - 40, TH - 40
d.rounded_rectangle((bx1 - lw - 44, by1 - 60, bx1, by1), 30, fill="#ffffff", outline="#EF7A2A", width=5)
d.text((bx1 - lw / 2 - 22, by1 - 30), lab, font=fs, fill="#E0641C", anchor="mm")

img.convert("RGB").save(sys.argv[1])
print("title bbox", t, "subtitle size", size, "subtitle box", [round(v) for v in sub_box])
