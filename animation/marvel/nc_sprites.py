"""마블 예습 2편 릴스(나이트크롤러 중심)용 픽셀 그림 생성 — node 없이 Python(PIL)로 out/sprites 에 PNG 를 쓴다.

    python3 animation/marvel/nc_sprites.py            # 새 그림만 다시 쓰고 목록을 찍는다
    python3 animation/marvel/nc_sprites.py --sheet    # 확인용 확대 시트(downloads/marvel02_reels/nc_sprite_sheet.png)

기존 그림(jen_*·stm_*·bg_lake02 …)은 xmen02_short.px.js 빌드 결과를 그대로 쓰고, 여기서는
나이트크롤러(nc_*)·경호원(gd_*)·백악관(bg_wh_*)·성당(bg_church*)만 새로 그린다.
같은 48x48 몸 틀(fig: x0=10, 머리 중심 24,15, 발 43~45)이라 기존 인물과 크기·비율이 맞고,
그림 둘레에 1px 외곽선(k)을 둘러 50x50 으로 저장한다(엔진이 1.2배로 찍는다).

색: xmen.px.js 팔레트 (b #2f5fb8 파랑 피부, B #1d3c7a, n #5c86d8, y #f4c430, d #2b2b38, r #e23a3a …)
아이용: 피·상처 없음. 경호원은 총 대신 손전등을 든다.
"""
import os, sys
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out", "sprites")
DL = os.path.join(os.path.dirname(os.path.dirname(HERE)), "..", "downloads")

COL = {"k": "#1b1630", "w": "#f4f0ff", "W": "#c9c3dc", "y": "#f4c430", "Y": "#c8901c", "f": "#ffcf4a", "F": "#ff8a2a",
       "r": "#e23a3a", "R": "#9e1f2a", "b": "#2f5fb8", "B": "#1d3c7a", "n": "#5c86d8", "c": "#9fe7ff", "C": "#ffffff",
       "i": "#e8f4ff", "I": "#9fb8d8", "g": "#3fae5a", "G": "#22743c", "e": "#7a7a8a", "K": "#3a3350", "D": "#4a4a5e",
       "d": "#2b2b38", "v": "#8c5ad8", "V": "#c9a6ff", "j": "#6b4a2a", "x": "#b8864a", "X": "#8a6030", "a": "#ff9ec4",
       "m": "#c0283c", "o": "#ff7b2e", "s": "#f2c79a", "S": "#d39a72", "z": "#141024", "t": "#3c7a3c", "h": "#5a3a22",
       "H": "#3a2414", "u": "#8c5ad8", "U": "#c9a6ff", "P": "#ff9ec4"}
def c(k): return COL.get(k, k)


class CV:
    """48x48 (또는 지정 크기) 투명 판에 픽셀을 찍는다. 모든 좌표는 픽셀 단위."""
    def __init__(self, w=48, h=48, bg=None):
        self.w, self.h = w, h
        self.im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im)
        if bg: self.d.rectangle((0, 0, w - 1, h - 1), fill=c(bg))

    def px(self, x, y, col):
        x, y = round(x), round(y)
        if 0 <= x < self.w and 0 <= y < self.h: self.d.point((x, y), fill=c(col))

    def rect(self, x, y, w, h, col):
        if w <= 0 or h <= 0: return
        self.d.rectangle((round(x), round(y), round(x) + round(w) - 1, round(y) + round(h) - 1), fill=c(col))

    def hline(self, x, y, w, col): self.rect(x, y, w, 1, col)
    def vline(self, x, y, h, col): self.rect(x, y, 1, h, col)

    def line(self, x0, y0, x1, y1, col, w=1):
        if w <= 1:
            self.d.line((round(x0), round(y0), round(x1), round(y1)), fill=c(col)); return
        # 굵은 선: 정수 격자에 사각 점을 찍어 계단 없이 (픽셀 그림 느낌)
        n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
        for i in range(n + 1):
            u = i / n; x = x0 + (x1 - x0) * u; y = y0 + (y1 - y0) * u
            self.rect(round(x - (w - 1) / 2), round(y - (w - 1) / 2), w, w, col)

    def ellipse(self, x, y, w, h, col, outline=None):
        self.d.ellipse((round(x - w), round(y - h), round(x + w), round(y + h)),
                       fill=c(col) if col else None, outline=c(outline) if outline else None)

    def poly(self, pts, col):
        self.d.polygon([(round(a), round(b)) for a, b in pts], fill=c(col))


def outline(im, col="k"):
    """불투명 픽셀 둘레(상하좌우)에 1px 선을 두르고 판을 사방 1px 키운다 (48x48 → 50x50).
    이웃 검사는 원본 알파만 보고 하므로 선이 옆으로 번지지 않는다."""
    w, h = im.size
    a = im.load()
    out = Image.new("RGBA", (w + 2, h + 2), (0, 0, 0, 0)); out.paste(im.convert("RGBA"), (1, 1))
    o = out.load()
    for y in range(h + 2):
        for x in range(w + 2):
            if o[x, y][3] > 0: continue
            sx, sy = x - 1, y - 1                                   # 원본 좌표
            if not (0 <= sx < w and 0 <= sy < h): continue          # 원본 밖 (테두리)
            near = (a[sx, sy][3] == 0) and (
                (sx > 0 and a[sx - 1, sy][3] > 0) or (sx < w - 1 and a[sx + 1, sy][3] > 0)
                or (sy > 0 and a[sx, sy - 1][3] > 0) or (sy < h - 1 and a[sx, sy + 1][3] > 0))
            if near: o[x, y] = (0x1b, 0x16, 0x30, 255)
    return out


def save(name, cv, ol=True):
    im = outline(cv.im) if ol else cv.im
    os.makedirs(OUT, exist_ok=True); p = os.path.join(OUT, name + ".png"); im.save(p)
    return p


# ---------------------------------------------------------------- 공통 몸 (captain.px.js fig 와 같은 좌표)
SH = {"down": (1, 8), "fwd": (9, 1), "up": (3, -10), "back": (-6, 5), "punch": (12, 0), "wind": (-9, -3), "block": (7, -1)}

def fig(cv, front="down", back="down", stride=0, suit="d", arm="d", glove="b", legs="d", boots="B", belt="r", chest=None, face=None, head=None):
    x0 = 10
    bx, by = SH[back]; fx, fy = SH[front]
    cv.line(x0 + 8, 25, x0 + 8 + bx, 25 + by, arm, 3); cv.rect(x0 + 7 + bx, 24 + by, 3, 3, glove)         # 뒤팔
    cv.line(x0 + 11, 36, x0 + 11 - 4 * stride, 43, legs, 4); cv.line(x0 + 16, 36, x0 + 16 + 4 * stride, 43, legs, 4)
    cv.rect(x0 + 8 - 4 * stride, 42, 6, 3, boots); cv.rect(x0 + 14 + 4 * stride, 42, 6, 3, boots)        # 다리·신발
    cv.rect(x0 + 8, 23, 12, 14, suit)                                                                   # 몸통
    if chest: chest(cv, x0)
    cv.hline(x0 + 8, 34, 12, belt)
    if head: head(cv, x0 + 14, 15)
    else:
        cv.ellipse(x0 + 14, 15, 7, 7, "s"); cv.hline(x0 + 9, 21, 10, "S")
    if face: face(cv, x0 + 14, 15)
    cv.line(x0 + 19, 25, x0 + 19 + fx, 25 + fy, arm, 3); cv.rect(x0 + 18 + fx, 24 + fy, 3, 3, glove)     # 앞팔


# ---------------------------------------------------------------- 나이트크롤러 (파란 피부·뾰족 귀·노란 눈·꼬리)
NC_TAIL = [(30, 33), (37, 35), (42, 31), (44, 25)]      # 엉덩이 → 오른쪽 위로 솟은 꼬리

def nc_tail(cv, pts=None, col="b", tip="B"):
    pts = pts or NC_TAIL
    for a, b in zip(pts[:-1], pts[1:]):
        cv.line(a[0], a[1], b[0], b[1], col, 3)
    x, y = pts[-1]; cv.poly([(x - 3, y + 1), (x - 1, y - 5), (x + 2, y - 2), (x + 1, y + 2)], tip)          # 화살촉 꼬리 끝

def nc_face(expr="smile"):
    """파란 얼굴 (중심 hx,hy) — 남색 짧은 머리, 옆으로 뻗은 뾰족 귀, 노란 눈, 작은 송곳니."""
    def f(cv, hx, hy):
        cv.poly([(hx - 6, hy - 1), (hx - 11, hy - 5), (hx - 5, hy - 6)], "b")     # 옆으로 뺱은 뾰족 귀 (왼)
        cv.poly([(hx + 6, hy - 1), (hx + 11, hy - 5), (hx + 5, hy - 6)], "b")     # (오)
        cv.px(hx - 10, hy - 5, "B"); cv.px(hx + 10, hy - 5, "B")
        cv.ellipse(hx, hy, 7, 7, "b")                                              # 파란 얼굴
        cv.hline(hx - 4, hy + 6, 9, "B")                                          # 턱 그늘
        cv.rect(hx - 6, hy - 7, 13, 2, "d"); cv.rect(hx - 5, hy - 8, 9, 1, "d")    # 남색 짧은 머리
        cv.px(hx - 6, hy - 5, "d"); cv.px(hx + 5, hy - 5, "d")                    # 앞머리 결
        cv.rect(hx - 7, hy - 4, 1, 3, "d"); cv.rect(hx + 6, hy - 4, 1, 3, "d")    # 옆머리
        if expr == "smile":
            cv.rect(hx - 4, hy - 1, 3, 2, "y"); cv.rect(hx + 2, hy - 1, 3, 2, "y")
            cv.px(hx - 3, hy, "k"); cv.px(hx + 3, hy, "k")                        # 동공
            cv.px(hx - 3, hy + 4, "k"); cv.hline(hx - 2, hy + 4, 5, "k"); cv.px(hx + 3, hy + 4, "k")
            cv.px(hx - 2, hy + 5, "w"); cv.px(hx + 2, hy + 5, "w")                # 작은 송곳니
        elif expr == "talk":
            cv.rect(hx - 4, hy - 1, 3, 2, "y"); cv.rect(hx + 2, hy - 1, 3, 2, "y")
            cv.px(hx - 3, hy, "k"); cv.px(hx + 3, hy, "k")
            cv.rect(hx - 2, hy + 4, 5, 2, "R"); cv.px(hx - 2, hy + 4, "w"); cv.px(hx + 2, hy + 4, "w")
        elif expr == "sad":
            cv.hline(hx - 5, hy - 3, 3, "k"); cv.hline(hx + 2, hy - 3, 3, "k")     # 처진 눈썹
            cv.rect(hx - 4, hy - 1, 3, 2, "y"); cv.rect(hx + 2, hy - 1, 3, 2, "y")
            cv.px(hx - 3, hy, "k"); cv.px(hx + 3, hy, "k")
            cv.hline(hx - 1, hy + 5, 3, "S")
        elif expr == "glow":                                                       # 조종당할 때: 보랏빛 눈
            cv.rect(hx - 4, hy - 1, 3, 2, "V"); cv.rect(hx + 2, hy - 1, 3, 2, "V")
            cv.hline(hx - 1, hy + 4, 3, "v")
        elif expr == "wow":
            cv.rect(hx - 4, hy - 1, 2, 3, "k"); cv.rect(hx + 3, hy - 1, 2, 3, "k")
            cv.rect(hx - 1, hy + 3, 3, 2, "R")
    return f

def nc_chest(cv, x0):
    cv.rect(x0 + 11, 23, 6, 11, "r")            # 앞섶 빨간 안감
    cv.hline(x0 + 11, 23, 6, "R")
    cv.rect(x0 + 9, 23, 2, 11, "K")             # 재킷 깃
    cv.rect(x0 + 17, 23, 2, 11, "K")
    cv.px(x0 + 13, 27, "V")                     # 단추 하나

def nc_pose(name, front="down", back="down", stride=0, expr="smile", tail=None, extra=None):
    cv = CV()
    if extra: extra(cv, "before")
    nc_tail(cv, tail)
    fig(cv, front=front, back=back, stride=stride, suit="d", arm="d", glove="b", legs="d", boots="B", belt="r",
        chest=nc_chest, face=nc_face(expr))
    if extra: extra(cv, "after")
    return cv

def draw_nc_all():
    def wave_arm(cv, when):
        if when != "after": return
        cv.line(29, 26, 36, 13, "d", 3)                 # 팔을 위로 들어 손을 흔드는 자세
        cv.rect(34, 9, 5, 5, "b"); cv.rect(35, 8, 3, 2, "n")
        cv.px(33, 9, "b"); cv.px(33, 12, "b")            # 손가락
    save("nc_s", nc_pose("nc_s"))
    save("nc_t", nc_pose("nc_t", expr="talk"))
    save("nc_w1", nc_pose("nc_w1", stride=1, front="back", back="fwd"))
    save("nc_w2", nc_pose("nc_w2", stride=-1, front="fwd", back="back"))
    save("nc_sad", nc_pose("nc_sad", expr="sad", tail=[(30, 33), (37, 36), (43, 37), (46, 33)]))
    save("nc_wow", nc_pose("nc_wow", front="up", back="up", expr="wow"))
    save("nc_fwd", nc_pose("nc_fwd", front="fwd", back="back", expr="smile"))
    save("nc_wave", nc_pose("nc_wave", tail=[(30, 34), (39, 37), (45, 35), (47, 29)], extra=wave_arm))
    # 겁먹고 머리를 감싸는 자세: 두 팔을 머리로 올리고 얼굴을 살짝 아래로
    def hands(cv, when):
        if when != "after": return
        cv.line(16, 26, 17, 17, "d", 3); cv.line(32, 26, 31, 17, "d", 3)
        cv.rect(15, 13, 4, 4, "b"); cv.rect(29, 13, 4, 4, "b")            # 머리를 감싼 두 손
    save("nc_head", nc_pose("nc_head", front="up", back="up", expr="glow", tail=[(30, 33), (36, 37), (42, 38), (46, 35)], extra=hands))
    # 조종당하는 순간: 보랏빛 눈 + 고개 숙임
    def bow(cv, when):
        if when == "before": cv.px(0, 0, "k")
    save("nc_glow", nc_pose("nc_glow", expr="glow", tail=[(30, 33), (36, 34), (41, 30), (44, 25)]))
    # 쪼그려 앉음 (성당 구석): 몸을 7px 내리고 두 다리를 접어 앉는다 (발은 같은 바닥)
    cv = CV()
    nc_tail(cv, [(29, 36), (37, 40), (44, 38), (47, 33)])
    cv.line(24, 36, 18, 41, "d", 4); cv.line(18, 41, 15, 45, "d", 4)       # 왼다리 (접음)
    cv.line(26, 36, 31, 41, "d", 4); cv.line(31, 41, 34, 45, "d", 4)       # 오른다리
    cv.rect(11, 44, 7, 3, "B"); cv.rect(32, 44, 7, 3, "B")                 # 두 발
    cv.rect(18, 29, 12, 9, "d"); cv.hline(18, 36, 12, "r")                 # 몸통
    cv.rect(21, 29, 6, 6, "r"); cv.rect(18, 29, 2, 8, "K"); cv.rect(28, 29, 2, 8, "K")
    nc_face("sad")(cv, 24, 21)                                              # 얼굴 (아래를 봄)
    cv.line(18, 30, 15, 37, "d", 3); cv.rect(13, 36, 3, 3, "b")            # 무릎에 얹은 두 손
    cv.line(30, 30, 33, 37, "d", 3); cv.rect(32, 36, 3, 3, "b")
    save("nc_crouch", cv)


# ---------------------------------------------------------------- 경호원 (검은 정장·이어피스·손전등)
def gd_face(expr="flat"):
    def f(cv, hx, hy):
        cv.rect(hx - 6, hy - 8, 12, 3, "K")                                 # 짧은 머리
        cv.ellipse(hx, hy, 7, 7, "s"); cv.hline(hx - 4, hy + 6, 9, "S")
        cv.rect(hx - 3, hy - 1, 2, 2, "k"); cv.rect(hx + 2, hy - 1, 2, 2, "k")
        if expr == "wow": cv.hline(hx - 1, hy + 3, 3, "R")
        else: cv.hline(hx - 1, hy + 4, 3, "S")
        cv.rect(hx + 6, hy + 1, 2, 2, "W"); cv.rect(hx + 7, hy + 2, 1, 2, "e")   # 이어피스
    return f

def gd_chest(cv, x0):
    cv.rect(x0 + 12, 23, 4, 12, "w")     # 흰 셔츠
    cv.rect(x0 + 13, 23, 2, 5, "r")      # 빨간 넥타이
    cv.rect(x0 + 8, 23, 4, 8, "d"); cv.rect(x0 + 16, 23, 4, 8, "d")   # 재킷 앞섶

def gd_pose(name, front="down", back="down", stride=0, expr="flat", lamp=False):
    cv = CV()
    fig(cv, front=front, back=back, stride=stride, suit="d", arm="d", glove="s", legs="d", boots="k", belt="k",
        chest=gd_chest, face=gd_face(expr))
    if lamp: cv.rect(30, 33, 4, 2, "D"); cv.rect(34, 32, 2, 3, "C"); cv.rect(34, 32, 1, 3, "c")    # 손전등 (작게)
    return cv

def draw_gd_all():
    save("gd_s", gd_pose("gd_s", lamp=True))
    save("gd_w1", gd_pose("gd_w1", stride=1, front="back", back="fwd", lamp=True))
    save("gd_w2", gd_pose("gd_w2", stride=-1, front="fwd", back="back", lamp=True))
    save("gd_grab", gd_pose("gd_grab", front="punch", back="fwd"))
    save("gd_wow", gd_pose("gd_wow", front="up", back="up", expr="wow"))


# ---------------------------------------------------------------- 배경 (192x108)
def bg_lawn():
    cv = CV(192, 108, "#101a38")
    cv.rect(0, 0, 192, 58, "#16224a")
    for k in range(40): cv.px((k * 37 + 11) % 192, (k * 23) % 54, "w" if k % 3 else "W")
    cv.ellipse(150, 16, 8, 8, "i"); cv.ellipse(153, 13, 7, 7, "#16224a")       # 달
    cv.rect(0, 58, 192, 6, "#0d1430")                                          # 담장 위 어둠
    # 백악관 (흰 기둥 + 삼각 지붕 + 깃발)
    cv.rect(26, 34, 120, 26, "w"); cv.rect(26, 34, 120, 2, "W")
    cv.poly([(40, 30), (86, 14), (132, 30)], "w"); cv.hline(40, 30, 93, "W")
    cv.rect(84, 2, 2, 12, "W"); cv.rect(86, 3, 8, 5, "r")                      # 깃발
    for k in range(7): cv.rect(32 + k * 16, 36, 5, 22, "W"); cv.rect(33 + k * 16, 36, 3, 22, "w")   # 기둥
    cv.rect(80, 46, 12, 14, "B"); cv.hline(80, 46, 12, "W")                    # 정문
    for k in range(3): cv.rect(44 + k * 22, 40, 4, 5, "b"); cv.rect(104 + k * 20, 40, 4, 5, "b")    # 창문 불빛
    cv.rect(0, 60, 192, 6, "#1f2a52")
    cv.rect(0, 66, 192, 42, "#22384a"); cv.rect(0, 66, 192, 3, "#2e4a60")      # 잔디
    for k in range(26): cv.px((k * 43 + 7) % 192, 74 + (k % 5) * 6, "#2c4658")
    cv.rect(0, 96, 192, 12, "#182a36")                                          # 앞쪽 길
    for k in range(12): cv.rect(k * 17, 100, 9, 2, "#3a4a58")
    return cv

def bg_room():
    cv = CV(192, 108, "#3a2a30")
    cv.rect(0, 0, 192, 74, "#4a3440"); cv.rect(0, 0, 192, 4, "#2a1e24")        # 벽
    for k in range(4): cv.rect(6 + k * 48, 10, 34, 50, "#543c46"); cv.rect(8 + k * 48, 12, 30, 46, "#4a3440")   # 벽 패널
    cv.rect(0, 74, 192, 34, "#2a1c22")                                          # 마룻바닥
    cv.rect(0, 74, 192, 3, "#5a4048")
    for k in range(9): cv.hline(0, 80 + k * 3, 192, "#31212a")
    # 오른쪽 대통령 책상 + 램프
    cv.rect(132, 62, 54, 5, "j"); cv.rect(132, 67, 54, 10, "#5a3c26"); cv.rect(136, 77, 6, 12, "#4a3020"); cv.rect(176, 77, 6, 12, "#4a3020")
    cv.rect(176, 54, 8, 8, "y"); cv.rect(177, 55, 6, 5, "f"); cv.rect(179, 62, 2, 2, "y")     # 책상 램프 (책상 오른쪽 끝)
    cv.rect(136, 58, 14, 4, "w"); cv.rect(137, 59, 12, 2, "W")                  # 서류
    # 왼쪽 문 + 문틀
    cv.rect(4, 26, 26, 50, "#3a2a30"); cv.rect(6, 28, 22, 48, "j"); cv.rect(10, 32, 14, 18, "#5a3c26"); cv.rect(24, 52, 2, 2, "y")
    # 벽난로 (가운데) — 따뜻한 불빛
    cv.rect(60, 52, 40, 22, "#3a2a2a"); cv.rect(63, 56, 34, 18, "#20141a")
    cv.rect(66, 64, 28, 8, "R"); cv.rect(70, 62, 20, 5, "F"); cv.rect(76, 60, 8, 4, "f")
    cv.rect(58, 50, 44, 3, "#5a4048")
    # 천장 샹들리에
    cv.vline(96, 4, 8, "W"); cv.ellipse(96, 16, 12, 4, "y")
    for k in range(5): cv.vline(86 + k * 5, 12, 4, "f")
    return cv

def bg_church():
    cv = CV(192, 108, "#241a30")
    cv.rect(0, 0, 192, 78, "#2a2038")
    for k in range(9): cv.hline(0, 4 + k * 8, 192, "#2e2340")                  # 석재 줄눈
    # 가운데 큰 아치 + 스테인드글라스
    cv.rect(58, 14, 76, 64, "#3a2f4c"); cv.rect(60, 16, 72, 62, "#150e20")
    cv.poly([(58, 14), (96, 2), (134, 14)], "#3a2f4c"); cv.poly([(62, 14), (96, 5), (130, 14)], "#150e20")
    cols = ["r", "n", "y", "g", "v", "o", "b", "c", "r", "n"]
    for gy in range(6):
        for gx in range(8):
            col = cols[(gx + gy * 3) % len(cols)]
            x, y = 66 + gx * 8, 14 + gy * 8
            if (gx in (0, 7) and gy == 5) or gy > 5: continue
            cv.rect(x, y, 7, 7, col)
    for gx in range(1, 8): cv.vline(66 + gx * 8 - 1, 12, 46, "k")                # 창살
    for gy in range(1, 6): cv.hline(64, 14 + gy * 8 - 1, 64, "k")
    cv.poly([(64, 12), (96, 4), (128, 12)], "k"); cv.poly([(66, 12), (96, 7), (126, 12)], "v")
    # 양쪽 작은 아치 (어두운 유리)
    for x0 in (6, 142):
        cv.rect(x0, 32, 44, 46, "#3a2f4c"); cv.rect(x0 + 3, 34, 38, 44, "#1a1226")
        cv.poly([(x0, 32), (x0 + 22, 18), (x0 + 44, 32)], "#3a2f4c"); cv.poly([(x0 + 4, 32), (x0 + 22, 22), (x0 + 40, 32)], "#1a1226")
        cv.ellipse(x0 + 22, 34, 7, 6, "v"); cv.ellipse(x0 + 22, 34, 4, 3, "n")   # 작은 둥근 창
    # 기둥
    for x in (52, 136): cv.rect(x, 8, 6, 70, "#3a2f4c"); cv.rect(x + 1, 8, 2, 70, "#4a3d60")
    # 창 아래 따뜻한 빛이 바닥에 번진 자리
    for k in range(5): cv.hline(70 + k * 2, 80 + k * 4, 52 - k * 4, "#3a2c3c" if k % 2 else "#463244")
    # 돌바닥
    cv.rect(0, 78, 192, 30, "#2a2434"); cv.rect(0, 78, 192, 3, "#463c56")
    for k in range(8): cv.hline(0, 84 + k * 3, 192, "#241e30" if k % 2 else "#302a44")
    for k in range(7): cv.vline(k * 30 + 6, 78, 30, "#241e30")
    return cv


CHECKS = ["nc_s", "gd_s", "bg_wh_lawn", "bg_wh_room", "bg_church"]

def sheet():
    names = ["nc_s", "nc_t", "nc_w1", "nc_w2", "nc_wave", "nc_fwd", "nc_wow", "nc_sad", "nc_crouch", "nc_head", "nc_glow",
             "gd_s", "gd_grab", "gd_wow", "jen_s", "jen_look", "stm_s", "stm_t"]
    cell, pad = 120, 8
    cols = 6; rows = (len(names) + cols - 1) // cols
    sh = Image.new("RGB", (cols * (cell + pad) + pad, rows * (cell + pad) + pad), "#20242e")
    from PIL import ImageDraw as D
    d = D.Draw(sh)
    for i, n in enumerate(names):
        im = Image.open(os.path.join(OUT, n + ".png")).convert("RGBA").resize((cell, cell), Image.NEAREST)
        x = pad + (i % cols) * (cell + pad); y = pad + (i // cols) * (cell + pad)
        sh.paste(im, (x, y), im); d.text((x + 2, y + cell - 12), n, fill="#ffffff")
    p = os.path.join(os.path.dirname(HERE), "..", "..", "..", "downloads", "marvel02_reels")
    os.makedirs(p, exist_ok=True); out = os.path.abspath(os.path.join(p, "nc_sprite_sheet.png")); sh.save(out); return out

if __name__ == "__main__":
    draw_nc_all(); draw_gd_all()
    save("bg_wh_lawn", bg_lawn(), ol=False); save("bg_wh_room", bg_room(), ol=False); save("bg_church", bg_church(), ol=False)
    for n in CHECKS:
        im = Image.open(os.path.join(OUT, n + ".png")); print(n, im.size)
    if "--sheet" in sys.argv: print(sheet())
