"""1편 엑스맨 썸네일 (1280x720): 왼쪽 큰 울버린(발톱), 뒤에 프로페서 엑스 vs 매그니토, 오른쪽 큰 제목.
python3 animation/marvel/thumb_01.py <out.png>   (먼저 xmen.px.js 를 build 해서 out/anims/*.gif 가 있어야 함)"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "..", "fonts")
TW, TH = 1280, 720
INK = "#1b1630"


def frame(name, i):
    g = Image.open(os.path.join(HERE, "out", "anims", name + ".gif"))
    g.seek(i)
    return g.convert("RGBA")


def big(img, s):
    return img.resize((img.width * s, img.height * s), Image.NEAREST)


def outline(img):
    """1px dark line round the opaque pixels (as pxl's outline: "k"); grows the canvas 1px each side."""
    out = Image.new("RGBA", (img.width + 2, img.height + 2), (0, 0, 0, 0))
    a = Image.new("L", out.size, 0); a.paste(img.getchannel("A"), (1, 1))
    ring = a.filter(ImageFilter.MaxFilter(3))
    out.paste(Image.new("RGBA", out.size, INK), (0, 0), ring)
    out.alpha_composite(img, (1, 1))
    return out


# --- 배경: 128x72 픽셀 밤하늘 (10배), 1·2편과 같은 색. 제목 뒤에는 별을 두지 않는다
bg = Image.new("RGBA", (128, 72), "#141024")
d = ImageDraw.Draw(bg)
for y, col in [(18, "#1b1630"), (36, "#2a2240"), (52, "#3a3350")]:
    d.rectangle((0, y, 127, 71), fill=col)
for k in range(40):
    x, y = (k * 37 + 11) % 128, (k * 53 + 7) % 50
    if x > 52 and 9 < y < 60:
        continue
    d.point((x, y), fill="#f4f0ff" if k % 3 == 0 else "#7a7a8a")
d.rectangle((0, 64, 127, 71), fill="#3a3350"); d.line((0, 64, 127, 64), fill="#7a7a8a")
img = big(bg, 10)

# --- 뒤 왼쪽: 프로페서 엑스 (휠체어, 마음의 고리) 8배, 오른쪽(매그니토 쪽)을 본다
prof = big(frame("professor", 1), 8)
img.alpha_composite(prof, (-70, 150))

# --- 뒤 오른쪽 위: 매그니토 (빨간 투구·옷, 보라 망토), 왼쪽(프로페서 쪽)을 보며 손을 뻗는다. 1배로 그려 6배
m = Image.new("RGBA", (40, 46), (0, 0, 0, 0)); md = ImageDraw.Draw(m)
md.polygon([(16, 16), (27, 16), (38, 44), (10, 44)], fill="#6a3aa0")            # 보라 망토 (뒤로 펄럭)
md.polygon([(27, 16), (31, 16), (39, 40), (36, 44)], fill="#432470")
md.rectangle((15, 17, 26, 34), fill="#c0283c"); md.rectangle((18, 19, 23, 23), fill="#7a1830")   # 몸통, 가슴 무늬
md.rectangle((16, 35, 19, 44), fill="#7a1830"); md.rectangle((22, 35, 25, 44), fill="#7a1830")   # 다리
md.rectangle((4, 19, 15, 21), fill="#c0283c"); md.rectangle((1, 18, 4, 22), fill="#6a3aa0")      # 왼쪽으로 뻗은 팔, 보라 장갑
md.ellipse((12, 1, 28, 17), fill="#c0283c")                                       # 투구
md.rectangle((11, 7, 13, 13), fill="#7a1830"); md.rectangle((27, 7, 29, 13), fill="#7a1830")     # 투구 옆 날개
md.line((20, 1, 20, 5), fill="#7a1830")                                           # 투구 가운데 줄
md.rectangle((14, 7, 24, 15), fill="#f2c79a")                                     # 얼굴 (왼쪽을 봄)
md.point((16, 10), fill=INK); md.point((20, 10), fill=INK)                        # 눈
md.line((15, 9, 17, 9), fill=INK); md.line((19, 9, 21, 9), fill=INK)              # 찡그린 눈썹
md.line((16, 13, 19, 13), fill="#9e1f2a")
for x, y in [(0, 12), (3, 27), (8, 10)]:                                          # 끌어당기는 쇠 조각
    md.rectangle((x, y, x + 2, y + 1), fill="#c9c3dc"); md.point((x, y), fill="#f4f0ff")
img.alpha_composite(big(outline(m), 6), (390, 8))

# --- 앞: 울버린 상반신 12배 (뿔 포함 머리~가슴, 화면 높이 65%), 오른손을 들어 발톱 세 개를 비스듬히 뽑는다
src = frame("wolverine", 0)
body = src.crop((0, 0, 30, 38))                           # 뿔 끝(맨 윗줄)부터 가슴까지, 오른쪽 팔은 새로 그림
w = Image.new("RGBA", (52, 38), (0, 0, 0, 0))
w.alpha_composite(body, (0, 1))
wd = ImageDraw.Draw(w)
wd.rectangle((23, 25, 27, 37), fill=(0, 0, 0, 0))         # 내려 둔 오른팔 지우기
arm = Image.new("RGBA", (52, 38), (0, 0, 0, 0)); ad = ImageDraw.Draw(arm)
ad.polygon([(22, 26), (26, 24), (31, 19), (34, 22), (28, 29), (23, 31)], fill="#f4c430")   # 노란 팔 (어깨에서 위로)
ad.rectangle((30, 16, 35, 21), fill="#1d3c7a")            # 파란 장갑 주먹
blades = Image.new("RGBA", (52, 38), (0, 0, 0, 0)); bd = ImageDraw.Draw(blades)
for (a, b) in [((34, 16), (38, 3)), ((35, 18), (42, 6)), ((35, 20), (46, 10))]:   # 주먹에서 부채꼴로 위로
    bd.line((*a, *b), fill="#c9c3dc")
    bd.point(b, fill="#ffffff")
arm.alpha_composite(blades)
w.alpha_composite(arm)
wolv = outline(w)
W12 = big(wolv, 12)
img.alpha_composite(W12, (150, TH - W12.height + 12))

# --- 글씨
d = ImageDraw.Draw(img)
def F(name, size): return ImageFont.truetype(os.path.join(FONTS, name), size)

def outlined(xy, text, f, fill, thick=22, rim=12):
    d.text(xy, text, font=f, fill=INK, stroke_width=thick, stroke_fill=INK, anchor="ra")    # 진한 외곽선
    d.text(xy, text, font=f, fill=fill, stroke_width=rim, stroke_fill="#ffffff", anchor="ra")  # 흰 테두리
    return d.textbbox(xy, text, font=f, stroke_width=thick, anchor="ra")

RIGHT = 1240
t = outlined((RIGHT, 112), "엑스맨", F("BlackHanSans-Regular.ttf", 236), "#FFC21A")
f2 = F("BlackHanSans-Regular.ttf", 74)
l1 = outlined((RIGHT, t[3] + 22), "둠스데이 보기 전", f2, "#FF7A1A", 16, 9)
l2 = outlined((RIGHT, l1[3] + 14), "마블 예습 1편", f2, "#FFE033", 16, 9)

# --- 배지 (곶감 썸네일과 같은 자리)
fb = F("NanumGothic-ExtraBold.ttf", 34)
lab = "엉뚱한 동화극장 #1"; lw = fb.getlength(lab)
d.rounded_rectangle((48, 34, 48 + lw + 44, 96), 31, fill="#EF7A2A")
d.text((48 + 22, 65), lab, font=fb, fill="#ffffff", anchor="lm")
fs = F("NanumGothic-ExtraBold.ttf", 32)
lab = "과학 한 스푼!"; lw = fs.getlength(lab)
bx1, by1 = TW - 40, TH - 40
d.rounded_rectangle((bx1 - lw - 44, by1 - 60, bx1, by1), 30, fill="#ffffff", outline="#EF7A2A", width=5)
d.text((bx1 - lw / 2 - 22, by1 - 30), lab, font=fs, fill="#E0641C", anchor="mm")

img.convert("RGB").save(sys.argv[1])
print("wolverine", W12.size, "top", TH - W12.height + 12, "| title", t, "| line1", l1, "| line2", l2)
