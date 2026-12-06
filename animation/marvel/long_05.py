"""마블 예습 5편 "어벤져스: 인피니티 워" 긴 영상 (1920x1080, 674.6초, 90컷). 4편과 같은 cutengine (바뀐 컷만, 4코어).
5편 규칙: 고정 카메라(줌·팬·흔들림·플래시 없음), 인물 흔들림 없음(self.sway=False), 오른쪽 위 로고 고정,
          변하는 장면은 정지 단계 여러 개로 (사라짐: dust1→dust2→dust3), 맞으면 별·데굴데굴, 피·상처 없음.
시간: 컷 안 비율(0~1) 또는 "@n"(이 컷의 n번째 문장이 시작할 때), "@n+0.3"(그 문장의 30% 지점).
    python3 animation/marvel/long_05.py --list | --measure | --preview | --frames 12 300 | (없음: 최종 렌더)
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cutengine as E
from cutengine import L3
import long_04                      # 4편 소품(포털·번개·제트 불꽃 등)과 배경 움직임 설정도 함께 쓴다

C, lerp, ease = L3.C, L3.lerp, L3.ease
L3.COL.update({"u": "#6a3aa0", "U": "#432470", "Y": "#c8901c", "o": "#ff7b2e", "O": "#ffd27a", "h": "#5a3a22", "M": "#7a1830", "T": "#25502a", "J": "#3f2a18", "p": "#ff8f8f"})
GEM = ["b", "y", "r", "v", "g", "o"]          # 공간·마음·현실·힘·시간·영혼

# ---------------------------------------------------------------- 5편 소품 (그 자리에서만 그림)
def P_stones(cv, d, x, y, u, T, n=6, hi=-1, gap=14):
    for j in range(n):
        cx = x + j * gap; d.polygon([(cx, y - 5), (cx + 4, y), (cx, y + 5), (cx - 4, y)], fill=C(GEM[j]), outline=C("k")); d.point((cx - 1, y - 2), fill=C("C"))
        if j == hi: r = 8 + int(T * 4) % 2; d.ellipse((cx - r, y - r, cx + r, y + r), outline=C(GEM[j]))
def P_gauntlet(cv, d, x, y, u, T, n=0):
    d.rounded_rectangle((x, y, x + 28, y + 30), 5, fill=C("y"), outline=C("k")); d.rectangle((x + 2, y - 10, x + 26, y + 2), fill=C("y"), outline=C("k"))
    for j in range(4): d.line((x + 4 + j * 6, y - 10, x + 4 + j * 6, y), fill=C("Y"))
    for j in range(6):
        cx, cy = (x + 5 + j * 4, y + 6) if j < 5 else (x + 14, y + 18)
        d.ellipse((cx - 2, cy - 2, cx + 2, cy + 2), fill=C(GEM[j]) if j < n else C("Y"), outline=C("k"))
def P_donut(cv, d, x, y, u, T, dy=0):
    yy = y + ease(u) * dy
    d.ellipse((x - 44, yy - 13, x + 44, yy + 13), fill=C("e"), outline=C("k")); d.ellipse((x - 26, yy - 7, x + 26, yy + 7), fill=C("K"))
    for j in range(8): d.point((x - 38 + j * 11, yy + 8), fill=C("c" if (int(T * 3) + j) % 2 else "W"))
def P_webline(cv, d, x, y, u, T, x1=0, y1=0): d.line((x, y, x1, y1), fill=C("w")); d.line((x, y + 1, x1, y1 + 1), fill=C("W"))
def P_rope(cv, d, x, y, u, T):
    for j in range(3): d.ellipse((x - 10 + j, y - 4 + j * 3, x + 10 - j, y + 2 + j * 3), outline=C("o"))
def P_beam(cv, d, x, y, u, T, w=10, col="rainbow"):
    cols = "rofgbv" if col == "rainbow" else col
    for j in range(w): d.line((x + j, 0, x + j, y), fill=C(cols[(j * len(cols)) // w]))
def P_bus(cv, d, x, y, u, T, dx=0):
    xx = x + u * dx; d.rectangle((xx, y, xx + 52, y + 20), fill=C("y"), outline=C("k")); d.rectangle((xx + 4, y + 3, xx + 46, y + 9), fill=C("c"))
    for j in range(5): d.line((xx + 4 + j * 9, y + 3, xx + 4 + j * 9, y + 9), fill=C("Y"))
    for wx in (10, 40): d.ellipse((xx + wx - 4, y + 17, xx + wx + 4, y + 25), fill=C("k"))
    d.text((xx + 8, y + 11), "SCHOOL", fill=C("k"))
def P_eye(cv, d, x, y, u, T, glow=1):
    d.ellipse((x - 8, y - 6, x + 8, y + 6), fill=C("Y"), outline=C("k")); d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=C("g"))
    if glow and int(T * 3) % 2: d.ellipse((x - 11, y - 9, x + 11, y + 9), outline=C("g"))
def P_futures(cv, d, x, y, u, T, n0=1, n1=60):
    n = int(lerp(n0, n1, min(1, u * 1.3)))
    for j in range(n): cx, cy = x + (j % 12) * 10, y + (j // 12) * 10; d.ellipse((cx, cy, cx + 6, cy + 6), outline=C("g")); d.line((cx + 3, cy + 1, cx + 3, cy + 3), fill=C("g"))
def P_one(cv, d, x, y, u, T):
    d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=C("f"), outline=C("k")); d.text((x - 3, y - 6), "1", fill=C("k"))
def P_star(cv, d, x, y, u, T, r=16):
    d.ellipse((x - r - 4, y - r - 4, x + r + 4, y + r + 4), fill=C("b"), outline=C("k")); d.ellipse((x - r, y - r, x + r, y + r), fill=C("r"))
    pts = [(x + (r - 2 if k % 2 == 0 else (r - 2) * 0.42) * math.sin(k * math.pi / 5), y - (r - 2 if k % 2 == 0 else (r - 2) * 0.42) * math.cos(k * math.pi / 5)) for k in range(10)]
    d.polygon(pts, fill=C("f"))
def P_pager(cv, d, x, y, u, T, on=0):
    d.rounded_rectangle((x, y, x + 20, y + 14), 3, fill=C("d"), outline=C("k")); d.rectangle((x + 3, y + 3, x + 17, y + 9), fill=C("c") if not on else C("r"))
    if on: d.polygon([(x + 10, y + 3), (x + 12, y + 6), (x + 10, y + 9), (x + 8, y + 6)], fill=C("f"))
def P_people(cv, d, x, y, u, T, gone=0):
    """작은 사람들 줄. gone=1 이면 둘 중 하나가 반짝이 가루만 남는다 (단계 그림)."""
    for j in range(16):
        cx = x + (j % 8) * 12; cy = y + (j // 8) * 16
        if gone and j % 2:
            for q in range(4): d.point((cx + (q * 3) % 7, cy + 2 + (q * 5 + int(T * 6)) % 9), fill=C("f"))
        else: d.ellipse((cx + 1, cy, cx + 6, cy + 5), fill=C("s")); d.rectangle((cx + 1, cy + 6, cx + 6, cy + 12), fill=C("bgrvoy"[j % 6]))
def P_whitering(cv, d, x, y, u, T):     # 화면 전체가 번쩍이지 않고, 장갑에서 하얀 고리만 천천히 퍼진다
    for j in range(3):
        r = 6 + ((u * 120 + j * 30) % 120); d.ellipse((x - r, y - r * 0.6, x + r, y + r * 0.6), outline=C("w"))
def P_tear(cv, d, x, y, u, T): d.polygon([(x, y), (x + 2, y + 4), (x, y + 6), (x - 2, y + 4)], fill=C("c"))
def P_hand(cv, d, x, y, u, T, stage=0):
    """손가락 딱 — 단계 그림: 0 준비(엄지·가운뎃손가락 맞댐), 1 딱(가운뎃손가락이 손바닥에 부딪힘)."""
    d.rounded_rectangle((x, y + 14, x + 30, y + 44), 6, fill=C("s"), outline=C("k"))           # 손바닥
    d.rectangle((x + 30, y + 22, x + 40, y + 28), fill=C("s"), outline=C("k"))                    # 엄지
    if stage == 0:
        d.rectangle((x + 22, y + 2, x + 29, y + 24), fill=C("s"), outline=C("k")); d.rectangle((x + 14, y, x + 21, y + 16), fill=C("s"), outline=C("k"))
    else:
        d.rectangle((x + 22, y + 32, x + 32, y + 39), fill=C("s"), outline=C("k")); d.rectangle((x + 14, y, x + 21, y + 16), fill=C("s"), outline=C("k"))
        for j in range(3): r = 8 + j * 6; d.arc((x + 36 - r, y + 24 - r, x + 36 + r, y + 24 + r), -60, 60, fill=C("f"))
    for j in range(2): d.rectangle((x + 4 + j * 9, y + 6, x + 11 + j * 9, y + 16), fill=C("s"), outline=C("k"))
def P_camera(cv, d, x, y, u, T):
    d.rectangle((x, y, x + 30, y + 20), fill=C("d"), outline=C("k")); d.ellipse((x + 22, y + 2, x + 40, y + 18), fill=C("D"), outline=C("k")); d.ellipse((x + 27, y + 6, x + 35, y + 14), fill=C("c"))
    d.rectangle((x + 4, y + 4, x + 8, y + 7), fill=C("r" if int(T * 2) % 2 else "R")); d.rectangle((x + 10, y + 20, x + 14, y + 34), fill=C("K"))
def P_waves(cv, d, x, y, u, T):
    for j in range(3): r = 6 + j * 7 + int(T * 6) % 3; d.arc((x - r, y - r, x + r, y + r), -50, 50, fill=C("f"))
def P_glove(cv, d, x, y, u, T, kind="slip"):
    if kind == "slip": d.rounded_rectangle((x, y, x + 18, y + 24), 5, fill=C("c"), outline=C("k")); d.text((x + 4, y + 7), "~", fill=C("b"))
    else: d.rectangle((x, y + 6, x + 10, y + 20), fill=C("W"), outline=C("k")); [d.point((x + 2 + q * 2, y + 9 + (q % 2) * 4), fill=C("e")) for q in range(4)]
    d.line((x - 2, y - 2, x + 22, y + 26), fill=C("r"), width=2)
def P_branch(cv, d, x, y, u, T, x1=0):
    n = ease(min(1, u * 2)); xe = lerp(x, x1, n)
    d.line((x, y, xe, y), fill=C("j"), width=3)
    for j in range(int(abs(xe - x) // 10)): xx = x + (10 * (j + 1) if x1 > x else -10 * (j + 1)); d.line((xx, y, xx + 3, y - 6), fill=C("t"), width=2); d.point((xx + 3, y - 7), fill=C("g"))
def P_dome(cv, d, x, y, u, T): d.arc((x - 90, y - 40, x + 90, y + 40), 180, 360, fill=C("c")); d.arc((x - 88, y - 38, x + 88, y + 38), 180, 360, fill=C("n"))
def P_label(cv, d, x, y, u, T, text="", col="f"):
    w = 6 * len(text) + 6; d.rectangle((x, y, x + w, y + 11), fill=C("k")); d.text((x + 3, y + 1), text, fill=C(col))
def P_vs(cv, d, x, y, u, T):
    d.line((x, y, x + 6, y + 12), fill=C("r"), width=2); d.line((x + 6, y + 12, x + 12, y), fill=C("r"), width=2); d.text((x + 16, y + 2), "VS", fill=C("f"))
def P_planet(cv, d, x, y, u, T, col="b"):
    d.ellipse((x - 18, y - 18, x + 18, y + 18), fill=C(col), outline=C("k")); d.ellipse((x - 10, y - 8, x + 2, y + 2), fill=C("g")); d.ellipse((x + 4, y + 4, x + 12, y + 12), fill=C("g"))
def P_food(cv, d, x, y, u, T, n=3):
    for j in range(n): d.ellipse((x + j * 12, y, x + 9 + j * 12, y + 9), fill=C("r"), outline=C("k")); d.point((x + 4 + j * 12, y - 1), fill=C("g"))
def P_zz(cv, d, x, y, u, T): d.text((x, y - int(T * 4) % 6), "z", fill=C("w")); d.text((x + 6, y - 6 - int(T * 4 + 2) % 6), "Z", fill=C("w"))
def P_heart2(cv, d, x, y, u, T): d.ellipse((x - 5, y - 3, x, y + 2), fill=C("r")); d.ellipse((x, y - 3, x + 5, y + 2), fill=C("r")); d.polygon([(x - 5, y), (x + 5, y), (x, y + 7)], fill=C("r"))
for _n, _f in list(globals().items()):
    if _n.startswith("P_"): L3.PROPS[_n[2:]] = _f

L3.AMB.update({"bg_ship": "stars", "bg_sanctum": "dust", "bg_titan": "dust", "bg_forge": "stars", "bg_vormir": "stars", "bg_wakanda": "day", "bg_wakfield": "day",
               "bg_pod": "lab", "bg_debris": "stars", "bg_split": "stars", "bg_dusk": "city"})
G, HY = 48, 29          # 서 있는 인물 y, 큰 틀(타노스·헐크·헐크버스터) y

def S(bg, a=(), fx=(), sfx=()): return dict(bg=bg, a=[list(k) for k in a], fx=list(fx), sfx=list(sfx))
def alt(x, y, poses, t0=0.0, t1=1.0, n=6):
    """흔들지 않고 정지 자세를 번갈아 바꾼다 (n번): 말하기·고개 끄덕임 같은 작은 동작."""
    return [(("alt", t0, t1, j, n), x, y, poses[j % len(poses)]) for j in range(n)]
SPECS = [
 # ---- 1장면 인트로
 S("bg_title", [[(0, -50, G, "walk:irn"), (0.35, 14, G, "walk:irn"), (0.4, 14, G, "irn_u")], [(0.15, 200, G, "walk:spd!"), (0.5, 70, G, "walk:spd!"), (0.55, 70, G, "spd_u!")], [("@1", 128, G, "thx_u!")]],
   [("tw", 0.42, 30, 36), ("tw", 0.57, 86, 36), ("text", "@1", 1, 60, 14, "INFINITY WAR", "V")], [(0.4, "pop"), (0.55, "pop"), ("@1", "ting")]),
 S("bg_thanos", [[(0, 110, HY, "thn_s"), ("@2", 110, HY, "thn_g")]], [("text", "@2", 1, 20, 14, "THANOS", "V"), ("bubble", "@1", "@2", 40, 30, "?")], [("@2", "power")]),
 S("bg_space", [[(0, 110, HY, "thn_t")]], [("prop", 0, 1, "gauntlet", 30, 50, 6), ("text", "@1", 1, 14, 14, "6 STONES", "c")], [(0.1, "power")]),
 S("bg_title", [[(0, 20, G, "nom_s"), ("@1", 20, G, "nom_u")], [(0, 74, G, "irn_s!"), ("@1", 74, G, "irn_u!")], [(0, 128, G, "thx_s!"), ("@1", 128, G, "thx_u!")]],
   [("tw", "@1", 40, 30), ("tw", "@1+0.3", 94, 30), ("tw", "@1+0.6", 148, 30)], [("@1", "ting")]),
 # ---- 2장면 인피니티 스톤
 S("bg_space", [[(0, 20, G, "dst_t"), ("@1", 20, G, "dst_u")]], [("prop", "@1", 1, "stones", 86, 40, 6), ("text", "@2", 1, 80, 60, "INFINITY STONES", "f")], [("@1", "power"), ("@2", "ting")]),
 S("bg_space", [[(0, 14, G, "dst_t")]], [("prop", 0, 0.33, "stones", 90, 40, 1, 0), ("prop", 0.33, 0.66, "stones", 90, 40, 2, 1), ("prop", 0.66, 1, "stones", 90, 40, 3, 2),
   ("text", 0, 0.33, 86, 60, "SPACE", "b"), ("text", 0.33, 0.66, 100, 60, "MIND", "y"), ("text", 0.66, 1, 114, 60, "REALITY", "r")], [(0, "pop"), (0.33, "pop"), (0.66, "pop")]),
 S("bg_space", [[(0, 14, G, "dst_t")]], [("prop", 0, 0.33, "stones", 90, 40, 4, 3), ("prop", 0.33, 0.66, "stones", 90, 40, 5, 4), ("prop", 0.66, 1, "stones", 90, 40, 6, 5),
   ("text", 0, 0.33, 120, 60, "POWER", "v"), ("text", 0.33, 0.66, 134, 60, "TIME", "g"), ("text", 0.66, 1, 140, 60, "SOUL", "o")], [(0, "pop"), (0.33, "pop"), (0.66, "pop")]),
 S("bg_shield", [[(0, 20, G, "fury_t"), ("@1", 20, G, "fury_u")]], [("bubble", 0.05, "@1", 70, 26, "?"), ("prop", "@1", 1, "box", 110, 80, True), ("proj", "@1", 1, 120, 70, 120, 70, "cube", 0)], [("@1", "ting")]),
 S("bg_asgard", [[(0, 30, G, "lok_t"), ("@1", 30, G, "lok_u")]], [("proj", 0, "@1", 110, 60, 110, 60, "cube", 0), ("prop", "@1", 1, "stones", 120, 40, 2, 1)], [("@1", "power")]),
 # ---- 3장면 타노스의 생각
 S("bg_thanos", [[(0, 20, HY, "thn_s"), ("@1", 20, HY, "thn_fwd")]], [("prop", "@1", 1, "gauntlet", 120, 50, 0), ("prop", 0.05, "@1", "stones", 110, 30, 6)], [("@1", "clang")]),
 S("bg_thanos", [[(0, 20, HY, "thn6_s"), ("@1", 20, HY, "thn6_u")]], [("prop", 0, 1, "gauntlet", 120, 50, 6), ("bubble", "@1", 1, 120, 20, "?")], [(0.1, "power"), ("@1", "pop")]),
 S("bg_vormir", [[(0, 110, HY, "thn_t")]], [("prop", "@1", 1, "planet", 40, 40, "b"), ("prop", "@1", 1, "food", 22, 70, 1)], [("@1", "pop")]),
 S("bg_vormir", [[(0, 110, HY, "thn_t"), ("@1", 110, HY, "thn_s")]], [("prop", 0, 1, "people", 6, 56, 0), ("bubble", "@1", 1, 20, 30, "NO!"), ("text", "@1", 1, 16, 14, "X", "r")], [("@1", "bonk")]),
 # ---- 4장면 둘로 갈라진 어벤져스
 S("bg_split", [[(0, -50, G, "walk:irn"), (0.25, 20, G, "walk:irn"), (0.3, 20, G, "irn_s")] + alt(20, G, ["irn_t", "irn_s"], "@1", 1, 4), [(0, 250, G, "walk:nom!"), (0.3, 124, G, "walk:nom!"), (0.35, 124, G, "nom_s!")] + alt(124, G, ["nom_s!", "nom_t!"], "@1", 1, 4)],
   [("prop", "@1", 1, "vs", 82, 40)], [("@1", "clang")]),
 S("bg_split", [alt(20, G, ["irn_t~", "irn_u~"], 0, 0.5, 3) + [(0.5, 20, G, "irn_s")], [(0, 124, G, "nom_s!")] + alt(124, G, ["nom_t!~", "nom_u!~"], 0.5, 1, 3)],
   [("bubble", 0.1, 0.5, 30, 20, "RULES"), ("bubble", 0.5, 1, 120, 20, "FREE"), ("prop", 0, 1, "vs", 82, 40)], [(0.1, "pop"), (0.5, "pop")]),
 S("bg_split", [[(0, 20, G, "irn_u"), (0.25, 20, G, "irn_s"), ("@1", 20, G, "irn_s!"), ("@1+0.2", 20, G, "walk:irn!"), ("@1+0.8", -60, G, "walk:irn!")], [(0, 124, G, "nom_u!"), (0.25, 124, G, "nom_s!"), (0.4, 124, G, "nom_s"), (0.45, 124, G, "walk:nom"), (0.85, 230, G, "walk:nom")]],
   [("pow", 0.1, 96, 50, "r"), ("bubble", "@1", 1, 80, 20, "HMPH")], [(0.1, "clang")]),
 S("bg_night", [[(0, 130, G, "irn_s!"), (0.2, 130, G, "irn_t!"), ("@1", 130, G, "irn_s!")], [("@1", -50, G, "walk:spd"), ("@1+0.5", 40, G, "walk:spd"), ("@1+0.6", 40, G, "spd_u")]], [("bubble", 0, "@1", 100, 26, "HMM")], [("@1+0.6", "pop")]),
 S("bg_nyc", [[(0, 40, G, "spd_web"), (0.5, 40, G, "spd_u")]], [("prop", 0, 0.5, "webline", 64, 60, 150, 20), ("text", 0.3, 1, 100, 14, "SPIDER-MAN", "r")], [(0.05, "pew")]),
 S("bg_sanctum", [[(0, 10, G, "dst_magic")], [("@0+0.5", 120, G, "pan_s!"), ("@0+0.65", 120, G, "pan_u!")]], [("text", 0.1, "@0+0.5", 70, 14, "DOCTOR STRANGE", "o"), ("text", "@0+0.5", 1, 50, 14, "BLACK PANTHER", "V")], [(0.1, "power"), ("@0+0.65", "pop")]),
 S("bg_pod", [[(0, 10, G, "stl_s"), ("@1", 10, G, "stl_u")], [(0, 62, G, "gam_s")], [("@1", 104, G, "rkt_u")], [("@1", 142, G, "grt_s")]], [("text", "@1", 1, 50, 14, "GUARDIANS", "o")], [("@1", "pop")]),
 # ---- 5장면 우주의 배
 S("bg_debris", [], [("prop", 0, 1, "planet", 150, 30, "u"), ("tw", 0.2, 40, 40), ("tw", 0.6, 100, 60)], [(0.2, "ting")]),
 S("bg_ship", [[(0, 10, G, "thr_s"), (0.5, 10, G, "thr_t")], [(0, 62, G, "lok_s"), (0.3, 62, G, "lok_t")], [(0, 110, HY, "hlk_s")]], [], [(0.3, "pop")]),
 S("bg_ship", [[(0, 200, HY, "walk:thn!"), (0.35, 110, HY, "walk:thn!"), (0.4, 110, HY, "thn_fwd!"), ("@1", 110, HY, "thn_g!")], [(0, 30, G, "lok_s"), ("@1", 30, G, "lok_u")]],
   [("proj", "@1", "@1+0.6", 70, 60, 112, 70, "cube", 10), ("prop", "@1+0.6", 1, "stones", 120, 18, 1, 0)], [(0.4, "bonk"), ("@1", "power")]),
 S("bg_ship", [[(0, 10, HY, "hlk_u"), (0.3, 40, HY, "hlk_u"), (0.45, 30, 60, "tum:hlk_s"), (0.6, 10, HY, "hlk_s")], [(0, 120, HY, "thn_fwd!")]],
   [("pow", 0.4, 100, 60, "W"), ("stars", 0.6, 1, 36, 26)], [(0.4, "bonk")]),
 S("bg_night", [[(0, 70, G, "brc_s"), ("@1", 70, G, "brc_t")]], [("bubble", 0.1, "@1", 100, 26, "HUFF"), ("prop", "@1+0.3", 1, "beam", 150, 96, 10)], [("@1+0.3", "power")]),
 S("bg_thanos", [[(0, 110, HY, "thn_t!")]], [("prop", 0, 1, "stones", 20, 50, 1, 0), ("glow", 0.3, 1, 20, 50, 4, 12, "b")], [(0.3, "power")]),
 # ---- 6장면 뉴욕
 S("bg_sanctum", [[(0, 10, G, "dst_s"), ("@1+0.3", 10, G, "dst_u")], [("@1", 120, 0, "fly:brc_s"), ("@1+0.3", 120, G, "brc_s"), ("@1+0.5", 120, G, "brc_t")]],
   [("text", 0, "@1", 60, 14, "NEW YORK", "f"), ("pow", "@1+0.3", 140, 92, "W")], [("@1+0.3", "bonk")]),
 S("bg_sanctum", [[(0, 20, G, "dst_s")], [(0, 120, G, "brc_t!"), ("@1", 120, G, "brc_u!")]], [("bubble", "@1", 1, 70, 20, "THANOS!")], [("@1", "pop")]),
 S("bg_sanctum", [[(0, 60, G, "dst_t")]], [("prop", 0.2, 1, "eye", 120, 50), ("text", 0.4, 1, 108, 66, "TIME", "g")], [(0.2, "ting")]),
 S("bg_nycsky", [], [("prop", 0, 1, "donut", 96, -20, 50), ("text", 0.5, 1, 10, 80, "!", "r")], [(0.2, "power")]),
 S("bg_nyc", [[(0, 20, 20, "fly:irn_fly"), (0.4, 20, G, "irn_s"), (0.45, 20, G, "irn_u")]], [("prop", 0, 0.4, "jetflame", 30, 62), ("prop", "@0+0.45", 1, "bus", 100, 70, 0)], [(0.4, "pop")]),
 S("bg_nyc", [[(0, 110, G, "spd_s"), (0.2, 70, G, "walk:spd"), (0.3, 40, G, "spd_t"), ("@1", 40, G, "spd_t~"), ("@3", 40, G, "spd_u~")], [(0.3, 120, G, "irn_s!")]],
   [("prop", 0, 0.25, "bus", 110, 70, 0), ("bubble", "@1", "@3", 90, 20, "MR. STARK!")], [(0.3, "pop"), ("@3", "ting")]),
 S("bg_nyc", [[(0, 70, G - 20, "fly:dst_s"), (1, 70, -30, "fly:dst_s")], [(0, 140, G, "maw_s!")]], [("prop", 0, 1, "beam", 80, 96, 12, "cn"), ("prop", 0, 1, "donut", 96, -30)], [(0.1, "power")]),
 S("bg_space", [[(0, 30, 50, "fly:irn_fly"), (1, 60, 40, "fly:irn_fly")], [(0, 100, 50, "spd_u"), (1, 130, 40, "spd_u")]], [("prop", 0, 1, "donut", 100, 20, 0), ("prop", 0, 1, "jetflame", 40, 92)], [(0.1, "power")]),
 # ---- 7장면 가디언즈
 S("bg_debris", [[(0, 100, 20, "lie:thr_s"), (0.5, 100, 20, "lie:thr_s")], [("@1", 10, G, "stl_s"), ("@1+0.4", 10, G, "stl_u")]], [("text", 0, "@1", 20, 14, "SPACE", "c"), ("prop", 0, 1, "zz", 140, 30)], [("@1", "pop")]),
 S("bg_pod", [[(0, 10, G, "stl_t")], [(0, 60, G, "rkt_t"), ("@1", 60, G, "rkt_s")], [("@1", 110, G, "grt_s"), ("@1+0.4", 110, G, "grt_u")]],
   [("text", 0, "@1", 20, 14, "STAR-LORD  ROCKET", "o"), ("text", "@1", 1, 100, 14, "GROOT", "g")], [("@1", "pop")]),
 S("bg_pod", [[(0, 80, G, "grt_s"), ("@1", 80, G, "grt_t~")]], [("bubble", "@1", 1, 120, 26, "I AM GROOT")], [("@1", "pop")]),
 S("bg_pod", [[(0, 30, G, "rkt_t~")], [(0, 110, G, "grt_s!")]], [("prop", 0, "@1", "food", 80, 30, 3), ("prop", "@1", 1, "zz", 150, 30)], [(0.1, "pop"), ("@1", "pop")]),
 S("bg_forge", [[(0, 10, G, "thr_t"), ("@1", 10, G, "thr_s")], [("@1", 70, G, "rkt_s")], [("@1", 120, G, "grt_s")]], [("text", "@1", 1, 60, 14, "STAR FORGE", "f")], [("@1", "power")]),
 # ---- 8장면 가모라 (슬픔은 조용하게: 넘어지거나 떨어지는 모습 없음)
 S("bg_pod", [[(0, 70, G, "gam_s"), (0.4, 70, G, "gam_t")]], [("text", 0.1, 1, 60, 14, "GAMORA", "g")], [(0.1, "pop")]),
 S("bg_thanos", [[(0, 20, G, "gam_s"), ("@1", 20, G, "walk:gam!"), ("@1+0.9", -60, G, "walk:gam!")], [(0, 110, HY, "thn_s!")]], [("prop", 0, "@1", "heart2", 40, 26)], [("@1", "pop")]),
 S("bg_vormir", [[(0, 60, G, "gam_t")]], [("prop", 0.2, 1, "stones", 140, 40, 6, 5), ("glow", 0.2, 1, 140, 40, 4, 12, "o")], [(0.2, "ting")]),
 S("bg_vormir", [[(0, 20, G, "gam_s")], [(0, 110, HY, "thn_s!")]], [("prop", 0.6, 1, "tear", 140, 46)], []),
 S("bg_vormir", [[(0, 110, HY, "thn_s")]], [("prop", 0, 1, "stones", 50, 30, 6, 5), ("glow", 0, 1, 50, 30, 4, 10, "o"), ("prop", 0.3, 1, "heart2", 30, 60)], [(0.1, "ting")]),
 S("bg_vormir", [[(0, 110, HY, "thn_s")]], [("prop", "@1", 1, "tear", 140, 46), ("prop", 0, 1, "stones", 30, 40, 6, 5)], [("@1", "pop")]),
 # ---- 9장면 타이탄
 S("bg_titan", [[("@1", 4, G, "irn_s")], [("@1+0.2", 50, G, "spd_s")], [("@1+0.4", 96, G, "dst_s")], [("@2", 142, G, "stl_s!")]], [("text", 0, "@1", 70, 14, "TITAN", "R")], [("@1", "pop"), ("@1+0.4", "pop"), ("@2", "pop")]),
 S("bg_titan", [[(0, 70, G, "dst_magic")]], [("prop", 0, 1, "eye", 120, 40), ("glow", 0.2, 1, 120, 40, 4, 16, "g")], [(0.2, "power")]),
 S("bg_titan", [[(0, 20, G, "dst_t")]], [("prop", 0, "@1", "futures", 70, 20, 1, 48), ("prop", "@1", 1, "one", 130, 50), ("text", 0, "@1", 70, 80, "14,000,605", "g")], [("@1", "ting")]),
 # ---- 10장면 타이탄 싸움
 S("bg_titan", [[(0, 200, HY, "walk:thn5!"), (0.4, 110, HY, "walk:thn5!"), (0.45, 110, HY, "thn5_s!")], [("@1", 10, G, "irn_u")], [("@1", 56, G, "spd_u")]], [("pow", 0.45, 140, 92, "W")], [(0.45, "bonk"), ("@1", "ting")]),
 S("bg_titan", [[(0, 110, HY, "thn5_s!")], [(0, 20, G, "spd_web"), ("@1", 20, G, "spd_s")], [("@1", 60, G, "dst_magic")]],
   [("prop", 0, "@1", "webline", 44, 60, 136, 46), ("prop", 0.1, 1, "webline", 132, 44, 154, 44), ("prop", "@1+0.3", 1, "rope", 168, 70)], [(0.05, "pew"), ("@1+0.3", "power")]),
 S("bg_titan", [[(0, 110, HY, "thn5_s!")], [(0, 64, G, "irn_s")] + alt(64, G, ["irn_t", "irn_u"], 0.3, 1, 6), [(0, 4, G, "stl_s")] + alt(4, G, ["stl_t", "stl_u"], 0.3, 1, 6)],
   [("pow", 0.35, 112, 78, "W"), ("pow", 0.6, 116, 80, "f"), ("text", "@1", 1, 40, 14, "PULL!", "f")], [(0.3, "pop"), ("@1", "pop")]),
 S("bg_titan", [[(0, 20, G, "stl_t~")], [(0, 110, HY, "thn5_s!")]], [("bubble", 0.3, 1, 60, 20, "GAMORA?"), ("text", 0.6, 1, 130, 14, "!", "r")], [(0.6, "bonk")]),
 S("bg_titan", [[(0, 110, HY, "thn5_fwd!")], [(0, 40, G, "irn_s"), (0.2, 10, 60, "tum:irn_dizzy"), (0.4, 4, G, "irn_dizzy")], [(0, 70, G, "stl_s"), (0.2, 40, 60, "tum:stl_s"), (0.4, 50, G, "stl_s")]],
   [("pow", 0.15, 90, 60, "W"), ("stars", 0.4, 1, 20, 30), ("bubble", "@1", 1, 60, 20, "SO CLOSE")], [(0.15, "bonk"), ("@1", "boing")]),
 # ---- 11장면 시간의 돌
 S("bg_titan", [[(0, 110, HY, "thn5_fwd!")], [(0, 10, G, "irn_dizzy"), (0.3, 10, G, "irn_s")], [("@1", 60, G, "dst_t")]], [("stars", 0, 0.3, 26, 30)], [("@1", "pop")]),
 S("bg_titan", [[(0, 30, G, "dst_t~")], [(0, 110, HY, "thn5_s!")]], [("prop", "@1", 1, "eye", 70, 40, 0), ("bubble", "@2", 1, 120, 10, "?!")], [("@1", "ting"), ("@2", "pop")]),
 S("bg_titan", [[(0, 40, G, "dst_t")]], [("prop", 0, 1, "one", 120, 40), ("prop", 0.3, 1, "futures", 100, 60, 1, 12)], [(0.3, "ting")]),
 S("bg_titan", [[(0, 20, G, "irn_s")], [(0, 70, G, "dst_s")], [("@1", 130, G, "stl_t!"), ("@2", 130, G, "stl_u!")]], [("bubble", "@1", 1, 110, 20, "WHY?")], [("@1", "pop")]),
 S("bg_titan", [[(0, 70, G, "dst_t")]], [("text", "@1", 1, 30, 14, "ONLY WAY", "g"), ("prop", "@1", 1, "one", 150, 40)], [("@1", "ting")]),
 # ---- 12장면 비전과 와칸다
 S("bg_night", [[(0, 70, G, "vis_s"), ("@2", 70, G, "vis_t")]], [("prop", 0, "@2", "stones", 120, 40, 2, 1), ("glow", "@1", 1, 95, 51, 2, 8, "y")], [("@1", "ting")]),
 S("bg_night", [[(0, 20, G, "vis_s")], [("@1", 200, G, "walk:nom!"), ("@1+0.6", 80, G, "walk:nom!"), ("@1+0.7", 80, G, "nom_u!")], [("@1", 250, G, "walk:wid!"), ("@1+0.8", 130, G, "walk:wid!"), ("@1+0.9", 130, G, "wid_s!")]],
   [("text", 0, "@1", 70, 14, "VISION", "g")], [("@1+0.7", "pop")]),
 S("bg_wakanda", [[(0, 20, G, "pan_s"), ("@1", 20, G, "pan_t")], [(0, 70, G, "vis_s")], [(0, 120, G, "nom_s")]], [("text", 0.1, 1, 70, 14, "WAKANDA", "f"), ("proj", "@1", 1, 168, 70, 168, 70, "shield_s", 0)], [(0.1, "ting")]),
 S("bg_wakanda", [[(0, 10, G, "wak_s")], [(0, 56, G, "pan_t~"), ("@2", 56, G, "pan_u~")], [(0, 110, G, "vis_s")]], [("text", 0, "@1", 120, 14, "VIBRANIUM", "c")], [("@1", "pop"), ("@2", "ting")]),
 # ---- 13장면 와칸다 전투
 S("bg_wakfield", [[(0, 100, G, "out_s!")], [(0.1, 142, G, "out_s!")], [("@1", 10, G, "pan_u")], [("@1+0.2", 56, G, "wak_s")]], [("prop", 0, 1, "dome", 96, 60), ("tw", "@1", 30, 30)], [(0.1, "power"), ("@1", "pop")]),
 S("bg_wakfield", [[(0, 0, HY, "hbk_s"), (0.5, 0, HY, "hbk_u")], [(0, 90, G, "nom_u")], [(0, 140, G, "wid_s!")]], [("text", 0.1, 1, 40, 14, "HULKBUSTER", "f")], [(0.5, "clang")]),
 S("bg_wakfield", [[(0, 10, G, "nom_s"), ("@1", 10, G, "nom_u"), ("@2", 10, G, "nom_s")], [(0, 200, G, "walk:out!"), (0.3, 70, G, "walk:out!"), (0.32, 70, G, "out_s!")], [(0.15, 230, G, "walk:out!"), (0.5, 115, G, "walk:out!"), (0.52, 115, G, "out_s!")],
   [(0.3, 250, G, "walk:out!"), (0.7, 150, G, "walk:out!"), (0.72, 150, G, "out_s!")]], [("text", "@2", 1, 60, 14, "!", "f"), ("prop", "@2", 1, "bolt", 100, 40, 0)], [("@2", "bonk")]),
 S("bg_wakfield", [[(0, 10, G, "nom_u")], [("@1", 76, G, "thx_swing"), ("@2", 76, G, "thx_u")], [("@1+0.3", 142, G, "rkt_u!")]], [("prop", "@1", "@1+0.6", "beam", 90, 96, 12), ("pow", "@1", 100, 70, "W")], [("@1", "power")]),
 S("bg_wakfield", [[(0, 0, G, "thx_swing"), (0.5, 0, G, "thx_u")], [(0, 120, G, "out_s!"), (0.3, 130, 60, "tum:out_dizzy"), (0.5, 140, G, "out_dizzy!")], [("@1", 76, G, "grt_arms"), ("@2", 76, G, "grt_t~")]],
   [("prop", 0.1, 0.4, "bolt", 140, 70, 0), ("stars", 0.5, 1, 160, 40), ("prop", "@1", 1, "branch", 120, 64, 136)], [(0.25, "power"), (0.3, "bonk"), ("@1", "pop")]),
 # ---- 14장면 타노스가 와칸다에
 S("bg_wakfield", [[(0, 200, HY, "walk:thn5!"), (0.35, 110, HY, "walk:thn5!"), (0.4, 110, HY, "thn5_s!")], [("@1", 10, G, "nom_u")], [("@1+0.3", 56, G, "pan_u")]], [], [(0.4, "bonk"), ("@1", "clang")]),
 S("bg_wakfield", [[(0, 110, HY, "thn5_fwd!")], [(0, 20, 60, "tum:nom_s"), (0.3, 0, G, "nom_s")], [("@1", 60, G, "vis_s"), ("@1+0.5", 56, 60, "lie:vis_down")]],
   [("stars", 0.3, "@1", 36, 30), ("prop", "@1+0.5", 1, "stones", 100, 40, 6, 1)], [(0.05, "bonk"), ("@1+0.5", "ting")]),
 S("bg_wakfield", [[(0, 110, HY, "thn6_u!")], [("@1", 10, 10, "fly:thx_swing"), ("@1+0.4", 40, G, "thx_swing")]], [("prop", 0, 1, "gauntlet", 30, 30, 6) if False else ("glow", 0, "@1", 120, 30, 4, 14, "f"), ("pow", "@1+0.4", 100, 60, "W")], [(0.05, "power"), ("@1+0.4", "clang")]),
 S("bg_wakfield", [[(0, 110, HY, "thn6_s!"), (0.25, 110, HY, "thn6_g!"), ("@1", 110, HY, "thn6_u!"), ("@1+0.4", 110, HY, "thn6_snap!")], [(0, 20, G, "thx_swing"), (0.2, 20, G, "thx_s"), ("@1", 20, G, "thx_u")]],
   [("text", "@1+0.4", 1, 120, 10, "SNAP", "f"), ("prop", "@1+0.4", 1, "waves", 140, 30)], [("@1+0.4", "pop")]),
 # ---- 15장면 사라짐 (반짝이 가루, 정지 단계)
 S("bg_wakfield", [[(0, 110, HY, "thn6_snap!")]], [("prop", 0.05, "@2", "whitering", 120, 40), ("text", "@3", 1, 20, 14, "SHHH", "W"), ("prop", "@3", 1, "people", 10, 60, 0)], [(0.05, "ting")]),
 S("bg_wakfield", [[(0, 20, G, "wak_s"), (0.35, 20, G, "dust1:wak_s"), (0.7, 20, G, "dust2:wak_s")], [(0, 110, G, "nom_s!")]], [], [(0.35, "ting")]),
 S("bg_wakfield", [[(0, 10, G, "pan_s"), (0.15, 10, G, "dust1:pan_s"), (0.3, 10, G, "dust3:pan_s")], [(0.35, 70, G, "grt_s"), (0.5, 70, G, "dust1:grt_s"), (0.6, 70, G, "dust3:grt_s")], [(0.62, 130, G, "spd_s"), (0.8, 130, G, "dust1:spd_s")]],
   [("text", 0.62, 1, 110, 14, "TITAN", "R")], [(0.15, "ting"), (0.5, "ting"), (0.8, "ting")]),
 S("bg_titan", [[(0, 40, G, "irn_s"), (0.3, 40, G, "irn_t")], [(0, 100, G, "dust2:spd_s"), (0.3, 100, G, "dust3:spd_s")]], [("prop", "@1", 1, "people", 96, 20, 1)], [(0.1, "ting")]),
 S("bg_wakfield", [[(0, 10, G, "nom_s"), ("@1", 10, 60, "lie:nom_s")], [(0, 70, G, "thx_s"), ("@1", 70, G, "thx_s")], [(0, 130, G, "wid_s!")]], [("prop", "@1", 1, "tear", 90, 30)], [("@1", "pop")]),
 # ---- 16장면 희망
 S("bg_dusk", [[(0, 60, G, "fury_t"), ("@1", 60, G, "fury_s")]], [("tw", 0.2, 40, 30), ("text", "@1", 1, 120, 14, "HOPE", "f")], [("@1", "ting")]),
 S("bg_dusk", [[(0, 30, G, "fury_s"), (0.3, 30, G, "fury_u")]], [("prop", 0.3, 1, "pager", 100, 40, 0)], [(0.3, "pop")]),
 S("bg_dusk", [[(0, 30, G, "fury_u")]], [("prop", 0, 1, "pager", 100, 40, 1), ("prop", "@1", 1, "star", 160, 30), ("text", "@1", 1, 96, 66, "CAPTAIN MARVEL", "r")], [("@1", "ting")]),
 S("bg_space", [[(0, 40, G, "dst_s")]], [("prop", 0, 1, "one", 130, 40), ("glow", 0, 1, 130, 40, 6, 14, "g"), ("text", "@2", 1, 100, 70, "HOPE", "f")], [("@2", "ting")]),
 # ---- 17장면 과학 한 스푼: 손가락 딱 소리
 S("bg_science", [[(0, 70, G - 6, "thn6_s") if False else (0, 110, HY, "thn6_snap!")]], [("text", 0, 1, 20, 14, "SCIENCE", "f"), ("prop", "@1", 1, "hand", 30, 40, 1), ("bubble", "@2", 1, 70, 26, "HOW?")], [(0.05, "ting"), ("@1", "pop")]),
 S("bg_lab", [[(0, 10, G, "ers_t")]], [("prop", 0, 1, "camera", 70, 50), ("prop", 0.4, 1, "hand", 140, 40, 0)], [(0.4, "pop")]),
 S("bg_lab", [[(0, 10, G, "ers_s")]], [("prop", 0, "@1", "hand", 80, 30, 1), ("prop", 0, 1, "waves", 130, 60), ("prop", "@1", 1, "hand", 80, 30, 0)], [(0.1, "pop"), ("@1", "pop")]),
 S("bg_lab", [[(0, 10, G, "ers_t")]], [("prop", 0, 0.5, "hand", 80, 30, 0), ("prop", 0.5, 1, "hand", 80, 30, 1), ("text", 0.5, 1, 130, 14, "FAST!", "f")], [(0.5, "pop")]),
 S("bg_science", [[(0, 40, G, "ers_u"), ("@1", 40, G, "ers_s")], [("@1", 120, G, "irn_t!"), ("@2", 120, G, "irn_u!")]], [("prop", "@2", 1, "hand", 70, 30, 1), ("prop", "@2", 1, "waves", 110, 54)], [("@2", "pop")]),
 S("bg_lab", [[(0, 10, G, "ers_t")]], [("prop", 0.1, 0.5, "glove", 90, 40, "slip"), ("prop", 0.5, 1, "glove", 130, 40, "thimble"), ("text", "@1", 1, 90, 74, "quiet...", "W")], [(0.1, "pop"), (0.5, "pop")]),
 S("bg_lab", [[(0, 10, G, "ers_t")]], [("prop", 0, 1, "hand", 90, 30, 1), ("prop", 0.3, 1, "waves", 140, 54)], [(0.3, "pop")]),
 S("bg_thanos", [[(0, 110, HY, "thn6_s!")]], [("prop", 0, 1, "gauntlet", 30, 40, 6), ("bubble", "@1", 1, 20, 20, "HARD!")], [("@1", "boing")]),
 # ---- 18장면 다음 편 예고
 S("bg_space", [[(0, 20, G, "nom_s"), ("@1", 20, G, "nom_u")], [(0, 74, G, "irn_s"), ("@1", 74, G, "irn_u")], [(0, 128, G, "thx_s!"), ("@1", 128, G, "thx_u!")]], [("tw", "@1", 40, 30), ("tw", "@1+0.3", 94, 30)], [("@1", "ting")]),
 S("bg_title", [[(0, 20, G, "nom_u")], [(0, 74, G, "irn_u")], [(0, 128, G, "thx_u!")]], [("text", 0, 1, 66, 14, "ENDGAME", "f")], [(0.05, "ting")]),
]

def resolve(ep):
    """ "@n" / "@n+f" 를 컷 안 비율로 바꾼다 (n번째 문장이 시작하는 때)."""
    def conv(v, c):
        if isinstance(v, tuple) and v and v[0] == "alt":
            t0, t1 = conv(v[1], c), conv(v[2], c); return t0 + (t1 - t0) * v[3] / v[4]
        if isinstance(v, str) and v.startswith("@"):
            n, _, f = v[1:].partition("+"); s = c["s"][int(n)]; t = s[1] + (float(f) if f else 0) * (s[2] - s[1])
            return max(0.0, min(1.0, (t - c["a"]) / (c["b"] - c["a"])))
        return v
    for c, sp in zip(ep.cuts, ep.specs):
        sp["a"] = [[tuple(conv(x, c) if i == 0 else x for i, x in enumerate(k)) for k in keys] for keys in sp["a"]]
        sp["fx"] = [tuple(conv(x, c) if i in (1, 2) else x for i, x in enumerate(e)) for e in sp["fx"]]
        sp["sfx"] = [(conv(t, c), kind) for t, kind in sp["sfx"]]

EP = E.Episode(rec="marvel-05", voice="엉뚱한동화극장_마블 05 어벤져스 인피니티 워편.wav", out="marvel05_full.mp4", layout="long",
               specs=SPECS, label="마블 예습 5편 · 어벤져스: 인피니티 워", group=9)
EP.sway, EP.logo, EP.rev = False, True, "5.0"
if len(EP.specs) == len(EP.cuts): resolve(EP)
if __name__ == "__main__":
    E.main(EP)
