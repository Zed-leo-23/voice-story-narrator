"""마블 예습 10편 "닥터 스트레인지: 대혼돈의 멀티버스" 긴 영상 (1920x1080 렌더 → 업로드용 720p, 625.7초, 92컷). 7~9편과 같은 규칙·엔진.
고정 카메라(줌·팬·흔들림·플래시 없음), 인물 흔들림 없음, 오른쪽 위 '엉뚱한 동화극장' 로고 고정, 변하는 장면은 정지 단계로. 컷 전환 효과음 없음.
말하는 사람만 입을 움직인다: 스트레인지(아빠)=dst_t / 과학 한 스푼의 아빠 줄도 같은 목소리라 dst_t. 해설 동안 인물은 _s·_u 등 입 없는 자세.
아이용: 피·상처 없음. 자동차 사고는 '쿵 별', 쓰러지는 히어로는 어질어질 별, 완다가 사라지는 장면은 돌가루·별빛으로 조용하게.
음성: Release story-marvel-10 녹음 그대로(새 녹음 없음). 갑자기 커진 음절 4곳만 차분하게 맞춘 사본 marvel10_voice_soft.wav
      (scripts/calm_fix_10.py, 길이 같음 → 시간표 그대로). 250Hz 넘는 비명 음절은 원본에서 0곳 (scripts/scream_scan_10.py).
그림: strange10.px.js → node animation/marvel/pxbuild_09.mjs animation/marvel/strange10.px.js (웡 wng 는 8편 shangchi.px.js)
    python3 animation/marvel/long_10.py --list | --measure | --frames 12 300 | --sheet | --encode720 | (없음: 최종 렌더)
"""
import json, math, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cutengine as E
from cutengine import L3
import long_04, long_05, long_06, long_09            # 앞 편 소품(포털·별·하트·눈물·사람들·주황 포털 …)
from long_05 import S, alt, resolve, G, HY

C, lerp, ease = L3.C, L3.lerp, L3.ease
L3.COL.update({"q": "#7fc8a0", "Q": "#4c8c74", "A": "#d86a9a", "S": "#d39a72", "H": "#3a2414", "u": "#6a3aa0", "U": "#432470", "M": "#7a1830", "a": "#ff9ec4"})
GG = 23            # 큰 문어 괴물(82x74) y: 발이 땅(96)에 닿게
BY = 80            # 젤리 모양 둘 y

# ---------------------------------------------------------------- 10편 소품 (그 자리에서만 그림, 화면 번쩍임 없음)
def _star(cx, cy, r, ri, rot=0.0):
    return [(cx + (r if k % 2 == 0 else ri) * math.sin(k * math.pi / 5 + rot), cy - (r if k % 2 == 0 else ri) * math.cos(k * math.pi / 5 + rot)) for k in range(10)]
def P_starport(cv, d, x, y, u, T, r=16):
    """아메리카의 별 모양 문: 별 테두리 세 겹 (색만 천천히 바뀜, 번쩍임 없음)."""
    for j in range(3):
        rr = r - j * 4 + (int(T * 4 + j) % 2); d.polygon(_star(x, y, rr, rr * 0.45), outline=C("cCV"[(j + int(T * 2)) % 3]))
    d.polygon(_star(x, y, r * 0.3, r * 0.14), fill=C("C"))
def P_starsmall(cv, d, x, y, u, T):
    d.polygon(_star(x, y, 5, 2.2), fill=C("f"), outline=C("k"))
def P_book(cv, d, x, y, u, T, glow=1, open_=0):
    """다크홀드: 검은 표지 나쁜 마법책 (보라 빛 고리가 느리게 깜빡)."""
    if open_: d.polygon([(x, y), (x + 10, y + 2), (x + 20, y), (x + 20, y + 10), (x + 10, y + 12), (x, y + 10)], fill=C("d"), outline=C("k")); d.line((x + 10, y + 2, x + 10, y + 12), fill=C("U"))
    else: d.rectangle((x, y, x + 14, y + 10), fill=C("d"), outline=C("k")); d.rectangle((x, y, x + 2, y + 10), fill=C("U")); d.ellipse((x + 6, y + 3, x + 10, y + 7), outline=C("V"))
    if glow and int(T * 2) % 2: d.ellipse((x - 4, y - 4, x + (24 if open_ else 18), y + 14), outline=C("u"))
def P_whisper(cv, d, x, y, u, T):
    """책이 속삭이는 보라 물결 세 줄."""
    for j in range(3):
        pts = [(x + k * 3, y + j * 5 + round(math.sin(k * 0.9 + T * 4 + j) * 1.5)) for k in range(9)]; d.line(pts, fill=C("V" if j % 2 else "u"))
def P_redmist(cv, d, x, y, u, T, r=10):
    """완다의 붉은 빛: 빙글빙글 도는 붉은 점."""
    for j in range(10):
        a = T * 2.4 + j * 0.63; rr = r * (0.6 + 0.4 * ((j % 3) / 2)); d.point((round(x + math.cos(a) * rr), round(y + math.sin(a) * rr * 0.7)), fill=C("rmp"[j % 3]))
def P_floaty(cv, d, x, y, u, T):
    """붉은 빛으로 둥둥 뜬 물건들 (컵·책·공)."""
    for j, (dx, kind) in enumerate([(0, "cup"), (18, "book"), (36, "ball")]):
        yy = y - 4 * ease(min(1, u * 3)) + round(math.sin(T * 2 + j) * 1); xx = x + dx
        if kind == "cup": d.rectangle((xx, yy, xx + 6, yy + 7), fill=C("w"), outline=C("m"))
        elif kind == "book": d.rectangle((xx, yy, xx + 9, yy + 6), fill=C("b"), outline=C("m"))
        else: d.ellipse((xx, yy, xx + 7, yy + 7), fill=C("f"), outline=C("m"))
def P_notes(cv, d, x, y, u, T, n=6):
    """음표 (천천히 위로)."""
    for j in range(n):
        xx = x + (j * 17) % 60; yy = y - ((T * 6 + j * 9) % 30); d.ellipse((xx, yy, xx + 3, yy + 2), fill=C("k")); d.line((xx + 3, yy + 1, xx + 3, yy - 6), fill=C("k")); d.line((xx + 3, yy - 6, xx + 6, yy - 4), fill=C("k"))
def P_mirtunnel(cv, d, x, y, u, T, n=8, w=20, h=60):
    """거울 속 거울: 안쪽으로 갈수록 작고, 조금 어둡고, 살짝 초록빛 (n 개, 정지 그림)."""
    for j in range(n):
        s = 1 - j * 0.1; k = j / max(1, n - 1); col = (round(200 - 150 * k), round(228 - 110 * k), round(244 - 170 * k))
        ww, hh = w * s, h * s; d.rectangle((x - ww / 2, y - hh / 2, x + ww / 2, y + hh / 2), outline="#%02x%02x%02x" % col)
def P_lightray(cv, d, x, y, u, T, x1=170, bounces=4):
    """빛 공이 두 거울 사이를 오가며 튕길 때마다 조금씩 어두워진다."""
    p = (u * bounces) % 1; b = int(u * bounces); xx = lerp(x, x1, p) if b % 2 == 0 else lerp(x1, x, p)
    lvl = max(60, 255 - b * 45); d.ellipse((xx - 3, y - 3, xx + 3, y + 3), fill=(lvl, lvl, round(lvl * 0.7)))
    d.line((x, y, x1, y), fill=C("W"))
def P_vines(cv, d, x, y, u, T, stage=1):
    """나쁜 마법이 착한 완다를 꽁꽁 묶는 붉은 덩굴 (단계마다 정지 그림)."""
    for j in range(stage * 2):
        yy = y + j * 6; d.arc((x - 16, yy - 4, x + 16, yy + 4), 0, 360, fill=C("m")); d.point((x - 14, yy), fill=C("M")); d.point((x + 14, yy), fill=C("M"))
def P_rocks(cv, d, x, y, u, T, stage=1):
    """와르르 무너지는 산: 돌 조각들 (단계마다 개수가 정해짐, 천천히 내려옴)."""
    for j in range(stage * 7):
        xx = x + (j * 23) % 120; yy = y + (j * 13) % 30 + (T * 8 + j * 5) % 18; s = 3 + j % 4
        d.polygon([(xx, yy), (xx + s, yy - 2), (xx + s + 2, yy + s), (xx + 1, yy + s + 1)], fill=C("De"[j % 2]), outline=C("k"))
def P_wisp(cv, d, x, y, u, T, x1=150, y1=40, col="m"):
    """마음이 옮겨 가는 길: 점선 곡선과 그 위를 가는 빛 공."""
    for k in range(0, 21):
        q = k / 20; px = lerp(x, x1, q); py = lerp(y, y1, q) - math.sin(q * math.pi) * 18
        if k % 2 == 0: d.point((round(px), round(py)), fill=C(col))
    q = ease(u); px = lerp(x, x1, q); py = lerp(y, y1, q) - math.sin(q * math.pi) * 18; d.ellipse((px - 3, py - 3, px + 3, py + 3), fill=C(col), outline=C("C"))
def P_cape(cv, d, x, y, u, T):
    """혼자 날아다니는 빨간 망토."""
    yy = y + round(math.sin(T * 3) * 2); d.polygon([(x, yy), (x + 14, yy), (x + 20, yy + 18), (x + 10, yy + 15), (x - 4, yy + 18)], fill=C("r"), outline=C("k")); d.line((x + 2, yy + 1, x + 12, yy + 1), fill=C("Y"))
def P_ringdraw(cv, d, x, y, u, T, r=12):
    """손가락으로 공중에 동그라미를 그림: 불꽃 원이 u 만큼 그려지고, 다 그리면 주황 문."""
    a1 = 360 * min(1, u * 1.6); d.arc((x - r, y - r, x + r, y + r), -90, -90 + a1, fill=C("o"), width=2)
    if u > 0.62: d.ellipse((x - r + 3, y - r + 3, x + r - 3, y + r - 3), fill=C("O")); d.ellipse((x - r + 5, y - r + 5, x + r - 5, y + r - 5), fill=C("#9ac8ec"))
    for q in range(6): a = math.radians(-90 + a1) + q * 0.4; d.point((round(x + math.cos(a) * (r + 2)), round(y + math.sin(a) * (r + 2))), fill=C("f"))
def P_shake(cv, d, x, y, u, T):
    """떨리는 손 표시 (작은 물결 두 줄)."""
    o = int(T * 8) % 2
    for j in range(2): d.line((x + j * 6, y + o, x + 2 + j * 6, y - 2 + o, x + 4 + j * 6, y + o), fill=C("k"))
def P_cake(cv, d, x, y, u, T):
    d.rectangle((x, y + 8, x + 20, y + 16), fill=C("w"), outline=C("k")); d.rectangle((x + 4, y, x + 16, y + 8), fill=C("w"), outline=C("k")); d.ellipse((x + 8, y - 4, x + 12, y), fill=C("a"))
def P_guests(cv, d, x, y, u, T, n=6):
    for j in range(n):
        cx = x + j * 14; d.ellipse((cx, y, cx + 8, y + 8), fill=C("s")); d.rectangle((cx, y + 8, cx + 8, y + 16), fill=C("bgDxRa"[j % 6]))
def P_scream(cv, d, x, y, u, T):
    """창밖에서 들린 큰 소리: 느낌표와 소리 물결."""
    d.text((x, y), "!!", fill=C("r"))
    for j in range(2): r = 5 + j * 4 + int(T * 4) % 2; d.arc((x - r + 4, y - r + 5, x + r + 4, y + r + 5), 300, 60, fill=C("k"))
def P_eye3(cv, d, x, y, u, T):
    """이마의 세 번째 눈 둘레 작은 빛살 (깜빡임 없이 천천히)."""
    for q in range(6): a = q * math.pi / 3 + T * 0.5; d.line((x + math.cos(a) * 4, y + math.sin(a) * 4, x + math.cos(a) * 7, y + math.sin(a) * 7), fill=C("f"))
def P_ache(cv, d, x, y, u, T):
    """지끈지끈: 머리 옆 작은 번개 두 개."""
    o = int(T * 6) % 2
    for j in (-1, 1): xx = x + j * 10; d.line((xx, y - 2 + o, xx + j * 3, y + 1 + o, xx, y + 3 + o, xx + j * 3, y + 6 + o), fill=C("f"))
def P_xmind(cv, d, x, y, u, T):
    """텔레파시 고리 (프로페서 엑스)."""
    for j in range(3): r = 6 + ((T * 6 + j * 5) % 15); d.ellipse((x - r, y - r * 0.5, x + r, y + r * 0.5), outline=C("V"))
def P_tvscreen(cv, d, x, y, u, T, what="kids"):
    """마음속 그림 (둥근 말풍선 구름 안에 작은 그림)."""
    d.ellipse((x - 26, y - 16, x + 26, y + 16), fill=C("w"), outline=C("k"))
    for k in range(3): d.ellipse((x - 34 + k * 4, y + 14 + k * 3, x - 30 + k * 4, y + 18 + k * 3), fill=C("w"), outline=C("k"))
    if what == "kids":
        for j, col in enumerate(("g", "b")): cx = x - 10 + j * 18; d.ellipse((cx - 4, y - 8, cx + 4, y), fill=C("s")); d.rectangle((cx - 4, y, cx + 4, y + 9), fill=C(col)); d.point((cx - 1, y - 5), fill=C("k")); d.point((cx + 2, y - 5), fill=C("k"))
        d.ellipse((x + 14, y - 12, x + 20, y - 6), fill=C("r"))
    elif what == "wanda":       # 마음속에 갇힌 착한 완다 (웃는 얼굴)
        d.ellipse((x - 8, y - 10, x + 8, y + 6), fill=C("#8a2e1e")); d.ellipse((x - 6, y - 7, x + 6, y + 5), fill=C("s")); d.point((x - 2, y - 2), fill=C("k")); d.point((x + 2, y - 2), fill=C("k")); d.line((x - 2, y + 2, x, y + 3, x + 2, y + 2), fill=C("R"))
    elif what == "monster":
        d.ellipse((x - 10, y - 10, x + 10, y + 6), fill=C("g")); d.ellipse((x - 4, y - 6, x + 4, y + 2), fill=C("w")); d.ellipse((x - 2, y - 4, x + 2, y), fill=C("k"))
        for j in range(5): d.line((x - 8 + j * 4, y + 5, x - 10 + j * 5, y + 13), fill=C("G"))
def P_dino(cv, d, x, y, u, T):
    """공룡 우주의 착한 초식 공룡 (목이 긴)."""
    d.ellipse((x - 14, y, x + 10, y + 12), fill=C("g"), outline=C("k")); d.line((x + 6, y + 3, x + 14, y - 14), fill=C("g"), width=4); d.ellipse((x + 11, y - 19, x + 21, y - 12), fill=C("g"), outline=C("k"))
    d.point((x + 17, y - 17), fill=C("k")); d.line((x - 14, y + 5, x - 24, y + 9), fill=C("g"), width=3)
    for dx in (-10, -2, 4): d.rectangle((x + dx, y + 11, x + dx + 3, y + 17), fill=C("G"))
def P_four(cv, d, x, y, u, T):
    d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=C("w"), outline=C("n")); d.text((x - 3, y - 6), "4", fill=C("n"))
def P_xbadge(cv, d, x, y, u, T):
    d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=C("f"), outline=C("k")); d.line((x - 5, y - 5, x + 5, y + 5), fill=C("k"), width=2); d.line((x + 5, y - 5, x - 5, y + 5), fill=C("k"), width=2)
def P_bookfx(cv, d, x, y, u, T):
    """책이 사라짐: 작은 보라 조각 (정지 단계)."""
    for j in range(10): d.point((x + (j * 7) % 22, y + (j * 5) % 12 - int(T * 4 + j) % 6), fill=C("V" if j % 2 else "u"))
def P_pals(cv, d, x, y, u, T):
    """다음 편: 블랙 팬서 얼굴 그림자 (검은 고양이 가면)."""
    d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=C("d"), outline=C("v")); d.polygon([(x - 12, y - 6), (x - 9, y - 16), (x - 4, y - 10)], fill=C("d")); d.polygon([(x + 12, y - 6), (x + 9, y - 16), (x + 4, y - 10)], fill=C("d"))
    d.rectangle((x - 7, y - 2, x - 3, y), fill=C("w")); d.rectangle((x + 3, y - 2, x + 7, y), fill=C("w")); d.line((x - 8, y + 4, x + 8, y + 4), fill=C("V"))
def P_bump(cv, d, x, y, u, T):
    """우주 둘이 천천히 다가와 콩 부딪힘 (그 뒤엔 작은 별)."""
    q = ease(min(1, u / 0.45)); dx = lerp(34, 13, q)
    for sx, col in ((-1, "b"), (1, "u")): cx = x + sx * dx; d.ellipse((cx - 12, y - 12, cx + 12, y + 12), fill=C(col), outline=C("k")); d.ellipse((cx - 5, y - 6, cx + 2, y + 1), fill=C("g" if col == "b" else "V"))
    if u >= 0.45: L3.orbit_stars(d, x, y - 14, T)
for _n, _f in list(globals().items()):
    if _n.startswith("P_"): L3.PROPS[_n[2:]] = _f
L3.AMB.update({"bg10_wed": "dust", "bg10_street": "day", "bg10_hosp": "lab", "bg10_road": "stars", "bg10_nepal": "day", "bg10_kamar": "dust", "bg10_multi": "stars",
               "bg10_paint": "dust", "bg10_dino": "day", "bg10_jelly": "dust", "bg10_music": "day", "bg10_illum": "dust", "bg10_mind": "dust", "bg10_hall": "lab",
               "bg10_wund": "stars", "bg10_ruin": "stars", "bg10_home": "dust", "bg10_mirror": "dust", "bg10_sea": "stars"})

SPECS = [
 # ---- 1장면 인트로
 S("bg_title", [[(0, -50, G, "walk:dst"), (0.6, 70, G, "walk:dst"), (0.65, 70, G, "dst_u")]], [("prop", 0.1, 1, "cape", 150, 30), ("tw", 0.66, 90, 36)], [(0.65, "pop")]),
 S("bg_title", [[(0, 30, G, "dst_s"), (0.4, 30, G, "dst_u")], [(0.2, 130, G, "ame_s!"), (0.6, 130, G, "ame_u!")]], [("text", 0.1, 1, 52, 14, "MULTIVERSE OF MADNESS", "V"), ("prop", 0.5, 1, "starport", 96, 58, 12)], [(0.1, "ting"), (0.5, "power")]),
 S("bg_sanctum", [[(0, 70, G, "dst_s"), ("@1", 70, G, "dst_magic")]], [("bubble", 0, "@1", 46, 18, "REMEMBER?"), ("prop", "@1", 1, "futures", 34, 8, 1, 60), ("text", "@1+0.6", 1, 120, 30, "14,000,605", "g")], [("@1", "power")]),
 S("bg9_queens", [[(0, 20, G, "dst_s"), ("@1", 20, G, "dst_u")], [(0, 128, G, "spd_s!"), ("@0+0.6", 128, G, "spd_u!")]], [("prop", 0.1, "@1", "rune", 96, 90, 0), ("text", "@1", 1, 54, 14, "TODAY'S HERO!", "f"), ("tw", "@1", 44, 40)], [("@1", "ting")]),
 S("bg10_multi", [[(0, 70, G, "dst_u")]], [("prop", 0, 1, "portals", 22, 22, 5), ("prop", "@1", 1, "starport", 30, 70, 12), ("prop", "@1", 1, "starport", 162, 70, 12), ("text", "@1", 1, 122, 56, "MULTIVERSE", "f")], [(0.05, "power"), ("@1", "ting")]),
 # ---- 2장면 닥터 스트레인지는 누구?
 S("bg_title", [[(0, -50, G, "walk:dst"), (0.5, 70, G, "walk:dst"), (0.55, 70, G, "dst_s")]], [("bubble", 0.6, 1, 54, 20, "WHO IS HE?")], [(0.6, "pop")]),
 S("bg10_hosp", [[(0, 60, G, "doc_s"), ("@1", 60, G, "doc_proud")]], [("text", 0.05, 1, 20, 14, "DR. STEPHEN STRANGE", "B"), ("prop", "@1", 1, "label", 120, 60, "BEST HANDS", "f")], [(0.05, "ting"), ("@1", "pop")]),
 S("bg10_hosp", [[(0, 40, G, "doc_s"), ("@1", 40, G, "doc_proud")]], [("text", 0, "@1", 110, 30, "EASY!", "g"), ("bubble", "@1", 1, 92, 22, "I'M THE BEST!"), ("tw", "@1+0.4", 70, 30)], [(0.1, "ting"), ("@1", "boing")]),
 S("bg10_road", [[(0, 70, G, "doc_s"), ("@0+0.5", 70, G, "doc_hurt"), ("@1", 70, G, "doc_shake")]], [("prop", 0, "@0+0.45", "car", 110, 82, "b"), ("pow", "@0+0.45", 120, 70, "f"), ("stars", "@0+0.5", "@1", 85, 36), ("prop", "@1", 1, "shake", 112, 62), ("text", "@1", 1, 20, 14, "NO MORE SURGERY...", "W")], [("@0+0.45", "bonk")]),
 S("bg10_nepal", [[(0, -50, G, "walk:doc"), ("@1", 40, G, "walk:doc"), ("@1+0.05", 40, G, "doc_s"), ("@2", 40, G, "doc_u")], [("@2", 130, G, "wng_s!")]], [("text", 0, "@1", 70, 10, "NEPAL", "B"), ("text", "@1", 1, 62, 10, "KAMAR-TAJ", "R"), ("prop", "@2+0.3", 1, "portals", 96, 24, 1)], [("@1", "ting"), ("@2+0.3", "power")]),
 S("bg10_kamar", [[(0, 40, G, "dst_magic")], [(0, 140, G, "wng_s!")]], [("prop", 0.02, "@1", "ringdraw", 100, 50, 14), ("prop", "@1", 1, "cape", 120, 18), ("text", "@1", 1, 20, 14, "CLOAK!", "r")], [(0.02, "power"), ("@1", "boing")]),
 S("bg10_kamar", [[(0, 70, G, "dst_s"), ("@1", 70, G, "dst_u")]], [("prop", 0, 1, "portals", 30, 24, 1), ("prop", 0, 1, "portals", 160, 24, 1), ("text", "@1", 1, 58, 10, "DOCTOR STRANGE", "o"), ("tw", "@1+0.3", 94, 36)], [("@1", "ting")]),
 # ---- 3장면 결혼식장과 문어 괴물
 S("bg10_wed", [[(0, 70, G, "chw_s")]], [("prop", 0, 1, "guests", 10, 74, 3), ("prop", 0, 1, "cake", 160, 66), ("text", 0.1, 1, 70, 6, "WEDDING", "a")], [(0.1, "ting")]),
 S("bg10_wed", [[(0, 50, G, "chw_s"), ("@1", 50, G, "chw_u")], [(0, 92, G, "grm_s")], [("@1", -50, G, "walk:dst"), ("@1+0.4", 8, G, "walk:dst"), ("@1+0.45", 8, G, "dst_sad")]],
   [("bubble", 0.05, "@1", 40, 14, "CHRISTINE"), ("prop", 0, 1, "heart2", 86, 32), ("prop", "@1+0.6", 1, "tear", 38, 36), ("prop", 0, 1, "cake", 160, 66)], [(0.05, "ting")]),
 S("bg10_wed", [[(0, 30, G, "dst_s")], [(0, 120, G, "chw_s!")]], [("prop", 0.1, 1, "scream", 166, 16), ("text", 0.2, 1, 56, 12, "OUTSIDE!", "r")], [(0.1, "bonk")]),
 S("bg10_street", [[(0, 200, GG, "grg_a!"), ("@0+0.6", 110, GG, "grg_a!"), ("@0+0.8", 110, GG, "grg_b!"), ("@1", 110, GG, "grg_a!")], [("@1", 66, G, "walk:ame!"), ("@1+0.5", 8, G, "walk:ame!"), ("@1+0.55", 8, G, "ame_scared")]],
   [("text", 0, "@1", 10, 10, "ONE BIG EYE!", "g"), ("bubble", "@1+0.1", "@1+0.6", 20, 20, "HELP!")], [(0.05, "boing"), ("@1", "pop")]),
 S("bg10_street", [[(0, 10, G, "dst_magic")], [(0, 54, G, "wng_u")], [(0, 110, GG, "grg_a!"), (0.6, 110, GG, "grg_dizzy!")]], [("glow", 0.05, 0.6, 150, 84, 12, 16, "o"), ("prop", 0.05, 0.6, "ringdraw", 98, 56, 8), ("stars", 0.6, 1, 150, 22)], [(0.05, "power"), (0.6, "bonk")]),
 S("bg10_street", [[(0, 20, G, "dst_s"), ("@1", 20, G, "dst_u")], [(0, 64, G, "wng_s")], [(0, 128, G, "ame_s!")]], [("text", 0, "@1", 66, 14, "!?", "f"), ("prop", "@1", 1, "starport", 160, 30, 10), ("bubble", "@1", 1, 120, 12, "NOT FROM HERE")], [(0.05, "pop"), ("@1", "ting")]),
 # ---- 4장면 아메리카 차베즈
 S("bg10_kamar", [[(0, 70, G, "ame_s"), ("@1", 70, G, "ame_u")]], [("text", 0.05, 1, 40, 12, "AMERICA CHAVEZ", "n"), ("prop", "@1", 1, "starsmall", 112, 34), ("tw", "@1+0.3", 96, 34)], [(0.05, "ting"), ("@1", "power")]),
 S("bg10_kamar", [[(0, 20, G, "ame_punch"), (0.6, 20, G, "ame_s")]], [("prop", 0.1, 1, "starport", 110, 50, 16), ("prop", 0.3, 1, "planet", 160, 30, "b")], [(0.1, "power")]),
 S("bg10_kamar", [[(0, 70, G, "ame_s"), (0.5, 70, G, "ame_scared")]], [("bubble", 0.1, 0.5, 50, 20, "HOW...?"), ("text", 0.5, 1, 116, 30, "?", "f")], [(0.5, "boing")]),
 S("bg10_street", [[(0, 30, G, "ame_scared")], [(0, 200, GG, "grg_a!"), (0.3, 120, GG, "grg_b!")]], [("prop", 0.4, 1, "starport", 70, 52, 15), ("text", 0.4, 1, 56, 12, "POP!", "f")], [(0.4, "power")]),
 S("bg10_multi", [[(0, -40, G, "walk:ame"), (0.6, 76, G, "walk:ame"), (0.65, 76, G, "ame_calm")]], [("prop", 0, 1, "starport", 30, 40, 10), ("prop", 0.3, 1, "starport", 160, 40, 10), ("text", 0.7, 1, 60, 12, "ALONE...", "W")], [(0.3, "ting")]),
 S("bg10_street", [[(0, 40, G, "ame_scared")], [(0, 110, GG, "grg_a!"), ("@1", 110, GG, "grg_b!")]], [("prop", 0, "@1", "book", 170, 10, 1), ("text", 0, 1, 130, 8, "WHO?", "V"), ("prop", "@1", 1, "redmist", 70, 40, 12)], [(0.05, "boing"), ("@1", "pop")]),
 # ---- 5장면 완다와 다크홀드
 S("bg10_kamar", [[(0, 70, G, "dst_s"), (0.5, 70, G, "dst_u")]], [("prop", 0.1, 1, "tvscreen", 140, 30, "monster"), ("text", 0.5, 1, 20, 12, "BAD MAGIC!", "u")], [(0.1, "ting")]),
 S("bg10_home", [[(0, -50, G, "walk:dst"), (0.4, 20, G, "walk:dst"), (0.45, 20, G, "dst_s")], [(0, 128, G, "wnd_s!"), ("@1", 128, G, "wnd_u!")]], [("text", "@1", 1, 92, 10, "WANDA", "r"), ("text", "@1+0.3", 1, 74, 22, "SCARLET WITCH", "m"), ("prop", "@1", 1, "redmist", 150, 34, 14)], [("@1", "power")]),
 S("bg10_home", [[(0, 60, G, "wnd_s"), ("@1", 60, G, "wnd_both"), ("@2", 60, G, "wnd_magic")]], [("text", 0, "@1", 90, 14, "AVENGERS", "b"), ("prop", "@1", 1, "floaty", 118, 40), ("prop", "@2", 1, "xmind", 150, 26)], [("@1", "power"), ("@2", "ting")]),
 S("bg10_home", [[(0, 70, G, "wnd_sad")]], [("prop", 0.2, 1, "tear", 92, 36), ("prop", 0.1, 1, "heart2", 120, 26), ("text", 0.5, 1, 110, 40, "LONELY", "W")], [(0.1, "ting")]),
 S("bg10_mind", [[(0, 50, G, "wnd_sad")]], [("prop", 0.2, 1, "book", 130, 70, 1, 1), ("text", 0.3, 1, 108, 50, "DARKHOLD", "V")], [(0.2, "pop")]),
 S("bg10_mind", [[(0, 50, G, "wnd_sad")]], [("prop", 0, 1, "book", 130, 70, 1, 1), ("prop", 0.1, 1, "whisper", 102, 50)], [(0.1, "ting")]),
 S("bg10_mind", [[(0, 30, G, "wnd_s")]], [("prop", 0, 1, "book", 140, 80, 1, 1), ("prop", 0.05, 1, "tvscreen", 136, 34, "kids"), ("prop", 0.5, 1, "heart2", 86, 28)], [(0.05, "ting")]),
 S("bg10_mind", [[(0, 30, G, "wnd_s"), (0.5, 30, G, "wnd_u")]], [("prop", 0, 1, "book", 140, 80, 1, 1), ("prop", 0.1, 1, "starsmall", 120, 30), ("prop", 0.4, 1, "tvscreen", 150, 34, "kids")], [(0.5, "power")]),
 # ---- 6장면 괴물을 보낸 건 완다
 S("bg10_mind", [[(0, 70, G, "wnd_both")]], [("prop", 0.1, 1, "tvscreen", 150, 30, "monster"), ("prop", 0, 1, "redmist", 96, 40, 14)], [(0.1, "power")]),
 S("bg10_kamar", [[(0, 20, G, "wnd_s"), ("@0+0.4", 20, G, "wnd_magic")], [("@1", 200, G, "walk:dst!"), ("@1+0.6", 128, G, "walk:dst!"), (1, 128, G, "dst_s!")]], [("prop", 0.2, "@1", "starsmall", 110, 40), ("prop", "@0+0.4", "@1", "redmist", 70, 50)], [("@0+0.4", "power")]),
 S("bg10_kamar", [[(0, 20, G, "wnd_s")], [(0, 128, G, "dst_t!")]], [("prop", 0.1, 1, "book", 46, 84, 1), ("bubble", 0.2, 1, 76, 18, "THE BOOK LIES")], [(0.2, "pop")]),
 S("bg10_kamar", [[(0, 20, G, "wnd_s")], [(0, 128, G, "dst_t!")]], [("prop", 0, 1, "heart2", 112, 30), ("text", 0.3, 1, 70, 14, "NOT REAL HAPPINESS", "W")], [(0.3, "ting")]),
 S("bg10_kamar", [[(0, 20, G, "wnd_s"), ("@1", 20, G, "wnd_both")], [(0, 128, G, "dst_s!")]], [("text", 0.1, "@1", 30, 12, "NO.", "r"), ("prop", "@1", 1, "redmist", 96, 40, 18)], [("@1", "power")]),
 S("bg10_kamar", [[(0, 6, G, "wnd_magic")], [(0, 70, G, "dst_magic!")], [(0, 128, G, "wng_u!")]], [("prop", 0, 1, "redmist", 46, 50, 12), ("prop", 0.3, 1, "rope", 160, 40), ("text", 0.5, 1, 20, 10, "TOO STRONG!", "r")], [(0.05, "power"), (0.3, "clang")]),
 S("bg10_kamar", [[(0, 70, G, "ame_scared")]], [("prop", 0.3, 1, "starport", 96, 40, 20), ("text", 0.3, 1, 140, 14, "POP!", "f")], [(0.3, "power")]),
 S("bg10_kamar", [[(0, 40, G, "dst_s"), (0.6, 70, 30, "dst_u")], [(0, 116, G, "ame_s!"), (0.6, 116, 30, "ame_u!")]], [("prop", 0, 1, "starport", 96, 40, 24), ("text", 0.7, 1, 70, 90, "WHOOOSH...", "V")], [(0.1, "power")]),
 # ---- 7장면 우주와 우주 사이
 S("bg10_multi", [[(0, 30, 20, "dst_u"), (1, 40, 40, "dst_u")], [(0, 130, 20, "ame_u!"), (1, 120, 40, "ame_u!")]], [("text", "@1", 1, 50, 4, "BETWEEN UNIVERSES", "f")], [("@1", "ting")]),
 S("bg10_paint", [[(0, 30, G, "dst_s")], [(0, 120, G, "ame_u!")]], [("text", 0.05, 0.33, 76, 10, "PAINT!", "r"), ("prop", 0.33, 1, "starport", 96, 30, 10), ("text", 0.66, 1, 68, 10, "DINOS!", "g"), ("prop", 0.66, 1, "dino", 150, 70)], [(0.33, "ting"), (0.66, "boing")]),
 S("bg10_jelly", [[(0, 50, BY, "blob_dst"), (0.5, 60, BY, "blob_dst")], [(0, 120, BY, "blob_ame"), (0.5, 110, BY, "blob_ame")]], [("text", 0.1, "@1", 76, 20, "JELLY!", "A"), ("text", "@1", 1, 54, 20, "MADNESS!", "V")], [(0.1, "boing"), ("@1", "pop")]),
 S("bg10_music", [[(0, -50, G, "walk:dst"), (0.4, 20, G, "walk:dst"), (0.45, 20, G, "dst_s")], [(0, -10, G, "walk:ame"), (0.4, 64, G, "walk:ame"), (0.45, 64, G, "ame_s")]], [("prop", 0.5, 1, "label", 112, 30, "GREEN=STOP", "g")], [(0.5, "ting")]),
 S("bg10_music", [[(0, 20, G, "dst_s")], [(0, 64, G, "ame_u")]], [("prop", 0, 1, "notes", 70, 70), ("text", 0.2, 1, 112, 8, "EAT MUSIC!", "u")], [(0.2, "ting")]),
 # ---- 8장면 일루미나티
 S("bg10_illum", [[(0, 20, G, "dst_s"), (0.4, 20, G, "dst_u")]], [("text", 0.4, 1, 100, 40, "WHO...?", "f")], [(0.4, "boing")]),
 S("bg10_illum", [[(0, 20, G, "dst_s")], [(0, 90, G, "prx_s!")], [(0, 140, G, "ccr_s!")]], [("text", 0.05, "@1", 58, 6, "ILLUMINATI", "f"), ("text", "@1", 1, 76, 6, "WHO?", "f")], [(0.05, "clang"), ("@1", "pop")]),
 S("bg10_illum", [[(0, 70, G, "prx_s")]], [("prop", "@0+0.5", 1, "label", 112, 70, "WHEELS", "f"), ("prop", "@1", 1, "xbadge", 130, 30), ("text", "@1", 1, 112, 14, "PROFESSOR X", "V")], [("@1", "ting")]),
 S("bg10_illum", [[(0, 70, G, "ccr_s"), ("@1", 70, G, "ccr_u")]], [("text", 0.1, 1, 112, 20, "PEGGY CARTER", "b"), ("text", "@1", 1, 112, 32, "CAPTAIN CARTER", "r")], [(0.1, "clang"), ("@1", "ting")]),
 S("bg10_illum", [[(0, 30, G, "peg_s"), ("@1", 30, G, "peggy_wave")], [("@1", 120, G, "ccr_u!")]], [("text", 0.05, "@1", 80, 14, "REMEMBER?", "W"), ("text", "@1+0.3", 1, 70, 6, "SUPER SOLDIER!", "f")], [("@1", "power")]),
 S("bg10_illum", [[(0, 60, G, "mrf_s"), ("@0+0.4", 60, G, "mrf_stretch")]], [("text", 0.05, 1, 110, 50, "STRETCH!", "n"), ("prop", "@1", 1, "four", 130, 30), ("text", "@1", 1, 112, 70, "MR. FANTASTIC", "n")], [("@0+0.4", "boing"), ("@1", "ting")]),
 S("bg10_illum", [[(0, 70, G, "mrf_u")]], [("prop", 0, 1, "label", 112, 30, "No.15", "f"), ("prop", "@1", 1, "four", 140, 60), ("text", "@1", 1, 104, 80, "FANTASTIC FOUR", "n")], [("@1", "ting")]),
 S("bg10_illum", [[(0, 10, G, "prx_s")], [(0, 70, G, "ccr_s")], [(0, 130, G, "mrf_s")]], [("prop", "@1", 1, "portals", 30, 20, 4), ("text", "@1", 1, 54, 8, "ALL CONNECTED!", "f")], [("@1", "ting")]),
 # ---- 9장면 완다가 쫓아오다
 S("bg10_illum", [[(0, 20, G, "dst_sad")], [(0, 100, G, "prx_s!")], [(0, 150, G, "ccr_s!")]], [("bubble", 0.05, "@1", 70, 16, "NOT TRUST"), ("prop", "@1", "@2", "label", 50, 20, "BIG MISTAKE", "r"), ("prop", "@2", 1, "redmist", 170, 30, 12), ("text", "@2", 1, 70, 6, "WANDA!", "r")],
   [("@1", "bonk"), ("@2", "power")]),
 S("bg10_mind", [[(0, 20, G, "wnd_s")], [(0, 140, G, "wnh_s!")]], [("prop", 0.1, 1, "wisp", 50, 40, 150, 40, "m"), ("text", "@1", 1, 54, 8, "MIND JUMP", "m")], [(0.1, "power")]),
 S("bg10_illum", [[(0, 20, G, "prx_mind")], [(0, 70, G, "ccr_s")], [(0, 150, G, "wnd_both!")]], [("prop", 0, 1, "redmist", 160, 40, 16), ("text", "@1", 1, 50, 8, "TOO STRONG!", "r")], [(0.05, "clang"), ("@1", "power")]),
 S("bg10_illum", [[(0, 10, G, "prx_dizzy"), ("@1", 10, G, "prx_mind")], [(0, 60, G, "ccr_dizzy")], [(0, 110, G, "mrf_dizzy")]], [("stars", 0, 1, 76, 40), ("stars", 0, 1, 126, 40), ("prop", "@1", 1, "xmind", 30, 30), ("prop", "@2", 1, "tvscreen", 160, 24, "wanda")], [(0.05, "bonk"), ("@1", "power")]),
 S("bg10_mind", [[(0, 40, G, "prx_s")], [(0, 120, G, "wnd_calm!")]], [("glow", 0.15, 1, 146, 70, 12, 12, "m"), ("glow", 0.35, 1, 146, 80, 12, 12, "m"), ("glow", 0.55, 1, 146, 90, 12, 12, "m"), ("bubble", 0.05, 1, 70, 20, "HELP...")], [(0.2, "ting")]),
 # ---- 10장면 마지막 방법
 S("bg10_hall", [[(0, 10, G, "walk:dst"), ("@1", 90, G, "walk:dst"), ("@2", 90, G, "dst_s")], [(0, -30, G, "walk:ame"), ("@1", 50, G, "walk:ame"), ("@2", 50, G, "ame_scared")], [("@1", -50, G, "walk:chs"), ("@2", 10, G, "walk:chs"), ("@2+0.05", 10, G, "chs_s")]],
   [("prop", "@2", 1, "redmist", 150, 40, 16), ("text", "@2", 1, 130, 8, "NO!", "r")], [("@2", "power")]),
 S("bg10_wund", [[(0, 70, G, "ame_scared")], [(0, 136, G, "wnd_magic!")], [("@1", 6, G, "dst_magic")]], [("prop", 0, 1, "redmist", 104, 40, 12), ("text", "@1", 1, 20, 8, "LAST WAY...", "W")], [(0.05, "power")]),
 S("bg10_ruin", [[(0, 110, G, "dds_lie")], [(0, 20, G, "dst_s"), (0.3, 20, G, "dst_magic")]], [("prop", 0.3, 1, "wisp", 60, 36, 130, 40, "V")], [(0.3, "power")]),
 S("bg10_ruin", [[(0, 110, G, "dds_s"), ("@1", 110, G, "dds_u")]], [("text", "@1", 1, 30, 8, "SPOOKY BODY", "V")], [(0.05, "ting")]),
 S("bg10_ruin", [[(0, 70, G, "dds_s"), ("@1", 70, G, "dds_u"), ("@2", 70, G, "dds_fly"), ("@2+0.5", 90, 24, "dds_fly")]], [("prop", 0, "@1", "heart2", 122, 30), ("text", 0.05, "@1", 112, 50, "WARM HEART", "a"), ("prop", "@1", "@2", "cape", 130, 30), ("text", "@2", 1, 30, 8, "MAGIC WINGS!", "u")], [(0.05, "ting"), ("@2", "power")]),
 # ---- 11장면 너 자신을 믿어 (스트레인지 목소리만 입이 움직임)
 S("bg10_wund", [[(0, 60, G, "dst_hug")], [(0, 100, G, "ame_s!")]], [("prop", 0.2, 1, "heart2", 96, 30)], [(0.2, "ting")]),
 S("bg10_wund", [[(0, 40, G, "dst_t")], [(0, 110, G, "ame_s!")]], [("prop", 0.1, 1, "starsmall", 140, 30), ("prop", "@1", 1, "heart2", 96, 26)], [(0.1, "ting")]),
 S("bg10_wund", [[(0, 40, G, "dst_t"), ("@1", 40, G, "dst_s")], [(0, 110, G, "ame_s!"), ("@1", 110, G, "ame_calm!")]], [("bubble", 0.05, "@1", 60, 16, "YOU CAN DO IT"), ("text", "@1", 1, 120, 30, "BREATHE...", "c")], [("@1", "ting")]),
 S("bg10_wund", [[(0, 110, G, "ame_punch!")]], [("prop", 0.1, 1, "starport", 70, 50, 18), ("text", "@1", 1, 130, 16, "I DID IT!", "f")], [(0.1, "power")]),
 S("bg10_wund", [[(0, 140, G, "ame_punch!")], [(0, 20, G, "wnd_s"), ("@1", 40, G, "wnd_s")]], [("prop", 0, 1, "starport", 96, 50, 20), ("prop", "@1", 1, "tvscreen", 70, 24, "kids")], [(0.05, "power")]),
 # ---- 12장면 아이들이 무서워해요
 S("bg10_home", [[(0, -40, G, "walk:wnd"), ("@1", 40, G, "walk:wnd"), ("@1+0.05", 40, G, "wnd_s")], [(0, 110, G, "kd1_s!"), ("@1", 120, G, "kd1_scared!")], [(0, 150, G, "kd2_s!"), ("@1", 160, G, "kd2_scared!")]], [], [("@1", "boing")]),
 S("bg10_home", [[(0, 10, G, "wnd_s")], [(0, 70, G, "kd1_scared!")], [(0, 112, G, "kd2_scared!")], [("@1", 200, G, "walk:wnh!"), ("@1+0.6", 158, G, "walk:wnh!"), (1, 158, G, "wnh_s!")]], [("text", 0.05, "@1", 110, 10, "SCARY!", "r"), ("prop", "@1+0.7", 1, "heart2", 150, 26)], [(0.05, "pop")]),
 S("bg10_home", [[(0, 30, G, "wnd_s"), ("@1", 30, G, "wnd_sad")], [(0, 90, G, "wnh_hug!")], [(0, 130, G, "kd1_hide!")], [(0, 155, G, "kd2_hide!")]], [("prop", "@1+0.4", 1, "tear", 66, 36)], [("@1", "ting")]),
 S("bg10_home", [[(0, 40, G, "wnd_sad")], [(0, 120, G, "wnh_hug!")], [(0, 160, G, "kd1_hide!")]], [("text", 0, "@1", 20, 10, "I WAS WRONG...", "W"), ("prop", "@1", 1, "tear", 76, 36), ("prop", "@1", 1, "heart2", 140, 24)], [(0.05, "ting")]),
 S("bg10_wund", [[(0, 70, G, "wnd_calm"), ("@1", 70, G, "wnd_u")]], [("bubble", 0.05, "@1", 40, 16, "PROTECT MOM"), ("prop", "@1", 1, "book", 120, 30, 0), ("prop", "@1+0.4", 1, "bookfx", 140, 30)], [("@1", "power")]),
 S("bg10_wund", [[(0, 70, G, "wnd_calm"), (0.4, 70, G, "dust1:wnd_calm"), (0.7, 70, G, "dust2:wnd_calm"), (0.9, 70, G, "dust3:wnd_calm")]], [("prop", 0.05, 0.5, "rocks", 30, 4, 1), ("prop", 0.5, 1, "rocks", 30, 4, 2)], [(0.05, "bonk")]),
 # ---- 13장면 세 번째 눈과 보라색 누나
 S("bg10_kamar", [[(0, 30, G, "ame_kar")], [(0, 140, G, "wng_s!"), ("@2", 140, G, "wng_u!")]], [("prop", "@2", 1, "heart2", 70, 28), ("text", "@2", 1, 60, 10, "NOT SCARED!", "f")], [(0.05, "power"), ("@2", "ting")]),
 S("bg10_street", [[(0, -50, G, "walk:dst"), (0.5, 70, G, "walk:dst"), (0.55, 70, G, "dst_ache")]], [("prop", 0.55, 1, "ache", 98, 50)], [(0.55, "bonk")]),
 S("bg10_street", [[(0, 70, G, "dst3_s"), ("@1", 70, G, "dst_s")]], [("prop", 0, "@1", "eye3", 98, 52), ("text", 0.1, "@1", 110, 20, "THIRD EYE!", "f"), ("prop", "@1", 1, "book", 130, 40, 0), ("text", "@1", 1, 112, 56, "THE PRICE", "u")], [(0.1, "ting")]),
 S("bg10_street", [[(0, 30, G, "dst3_s")], [(0.2, 160, G, "walk:cle!"), (0.5, 110, G, "walk:cle!"), (0.55, 110, G, "cle_s!")]], [("prop", 0.1, 0.5, "portals", 170, 40, 1), ("text", 0.6, 1, 120, 10, "WHO?", "V")], [(0.1, "power")]),
 S("bg10_street", [[(0, 30, G, "dst3_s")], alt(110, G, ["cle_u!", "cle_s!"], 0, 1, 5)], [("prop", 0.05, 1, "bump", 80, 26), ("text", 0.45, 1, 70, 4, "BUMP!", "f")], [(0.45, "bonk")]),
 S("bg10_street", [[(0, 30, G, "dst_smile"), (0.4, 90, G, "walk:dst"), ("@1", 140, G, "dst3_s")], [(0, 110, G, "cle_s!"), (0.4, 170, G, "walk:cle"), ("@1", 220, G, "cle_s")]], [("prop", 0.3, 1, "portals", 176, 40, 1), ("text", "@1", 1, 30, 10, "TO BE CONTINUED", "f")], [(0.3, "power"), ("@1", "ting")]),
 # ---- 14장면 과학 한 스푼: 마주 보는 거울
 S("bg10_mirror", [[(0, 70, G, "dst_s"), ("@1", 70, G, "dst_u")]], [("text", 0, "@1", 52, 6, "SCIENCE SPOON!", "f"), ("prop", "@1", 1, "portals", 90, 10, 3)], [(0.02, "ting")]),
 S("bg10_mirror", [[(0, 70, G, "ame_s"), (0.4, 70, G, "ame_u")]], [("text", 0.4, 1, 54, 6, "AT HOME!", "g")], [(0.4, "ting")]),
 S("bg10_mirror", [[(0, 80, G, "ame_s")]], [("prop", 0.2, 1, "label", 6, 6, "MIRROR", "b"), ("prop", 0.2, 1, "label", 140, 6, "MIRROR", "b")], [(0.2, "pop")]),
 S("bg10_mirror", [], [("prop", 0, "@1", "mirtunnel", 23, 51, 4), ("prop", "@1", 1, "mirtunnel", 23, 51, 8), ("prop", 0, 1, "mirtunnel", 169, 51, 6), ("text", "@1", 1, 60, 40, "TUNNEL!", "b")], [("@1", "ting")]),
 S("bg10_mirror", [], [("prop", 0, 1, "lightray", 34, 50, 158, 6), ("text", 0.05, 1, 70, 20, "BOUNCE!", "f")], [(0.05, "pew")]),
 S("bg10_mirror", [[(0, 80, G, "ame_s"), ("@1", 110, G, "ame_s!")], [("@1", 50, G, "dst_t")]], [("prop", 0, 1, "mirtunnel", 23, 51, 8), ("prop", 0, 1, "mirtunnel", 169, 51, 8)], [(0.1, "ting")]),
 S("bg10_mirror", [[(0, 80, G, "dst_t"), ("@1", 80, G, "dst_s")]], [("prop", 0.1, 1, "label", 88, 8, "WITH A GROWN-UP", "r"), ("prop", "@1", 1, "mirtunnel", 23, 51, 8)], [(0.1, "pop")]),
 S("bg10_mirror", [], [("prop", 0, 1, "mirtunnel", 23, 51, 9), ("prop", 0, 1, "mirtunnel", 169, 51, 9), ("text", 0.2, 1, 64, 40, "DARKER...", "e"), ("text", 0.5, 1, 64, 54, "GREENER!", "t")], [(0.2, "ting")]),
 S("bg10_mirror", [], [("prop", 0, 1, "lightray", 34, 50, 158, 5), ("text", 0.2, "@1", 70, 20, "NOT 100%", "f"), ("text", "@1", 1, 60, 20, "LESS & LESS", "W")], [(0.2, "pop")]),
 S("bg10_mirror", [[(0, 80, G, "ame_s"), ("@1", 80, G, "ame_u")]], [("prop", 0, 1, "mirtunnel", 23, 51, 10), ("text", 0.1, "@1", 110, 20, "DARK...", "d"), ("prop", "@1", 1, "portals", 120, 12, 2)], [("@1", "ting")]),
 # ---- 15장면 다음 편 예고
 S("bg10_sea", [[(0, 70, G, "dst_s")]], [("text", 0.1, 1, 50, 10, "UNDER THE SEA", "c"), ("prop", 0.3, 1, "lightfall", 0, 0, 1)], [(0.1, "ting")]),
 S("bg_wakanda", [[(0, 70, G, "dst_u")]], [("prop", 0.05, 1, "pals", 150, 30), ("text", "@1", 1, 30, 8, "WAKANDA FOREVER", "v"), ("text", "@2", 1, 40, 20, "SEE YOU NEXT TIME!", "f")], [(0.05, "ting"), ("@1", "power"), ("@2", "pop")]),
]

def cuts10(ep): return E.make_cuts(ep.S, ep.dur, group=7.5)
EP = E.Episode(rec="marvel-10", voice="marvel10_voice_soft.wav", out="marvel10_full.mp4", layout="long",
               specs=SPECS, label="마블 예습 10편 · 닥터 스트레인지: 대혼돈의 멀티버스", group=10, cuts=cuts10)
EP.sway, EP.logo, EP.rev = False, True, "10.0"
if len(EP.specs) == len(EP.cuts): resolve(EP)

def _encode(ep):
    import long_09 as L9
    old = L9.EP; L9.EP = ep
    try: return L9.encode720()
    finally: L9.EP = old

# ---------------------------------------------------------------- 60컷 대조 시트 (소품·의상·인물 일관성)
def sheet(n=60, out=None):
    import long_09 as L9
    old = L9.EP; L9.EP = EP
    try: return L9.sheet(n, out or os.path.join(EP.rec, "marvel10_check_60cuts.png"))
    finally: L9.EP = old

if __name__ == "__main__":
    a = sys.argv
    if "--sheet" in a: print(json.dumps(sheet(), ensure_ascii=False)); sys.exit()
    if "--encode720" in a: print(json.dumps(_encode(EP), ensure_ascii=False)); sys.exit()
    E.main(EP)
