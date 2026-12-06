"""마블 예습 4편 "어벤져스" 긴 영상 (1920x1080, 674.23초, 85컷). cutengine.py 로 컷마다 렌더(바뀐 컷만, 4코어).
    python3 animation/marvel/long_04.py --list | --measure | --preview | --frames 12 300 | (없음: 최종 렌더)
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cutengine as E
from cutengine import L3

# ---------------------------------------------------------------- 4편 소품 (그 자리에서만 그림, 화면 플래시 없음)
C, lerp, ease = L3.C, L3.lerp, L3.ease
def P_portal(cv, d, x, y, u, T, r=26):
    for j in range(5):
        rr = r - j * 4 + (int(T * 8 + j) % 2); d.ellipse((x - rr, y - rr * 0.6, x + rr, y + rr * 0.6), outline=C("cnVvC"[j]))
    d.ellipse((x - 6, y - 4, x + 6, y + 4), fill=C("k"))
def P_missile(cv, d, x, y, u, T):
    d.rectangle((x, y, x + 22, y + 5), fill=C("W")); d.polygon([(x + 22, y), (x + 28, y + 2), (x + 22, y + 5)], fill=C("r")); d.rectangle((x - 3, y + 1, x, y + 4), fill=C("F" if int(T * 10) % 2 else "f"))
def P_whale(cv, d, x, y, u, T, dx=0):
    xx = x + u * dx
    for j in range(8):
        cx = xx + j * 9; cy = y + math.sin(T * 3 + j * 0.7) * 3; r = 9 - j * 0.6
        d.ellipse((cx - r, cy - r * 0.7, cx + r, cy + r * 0.7), fill=C("e" if j % 2 else "D"))
    d.rectangle((xx - 10, y - 2, xx - 6, y + 2), fill=C("y"))
def P_bike(cv, d, x, y, u, T, dx=0, dy=0):
    xx, yy = x + u * dx, y + u * dy + math.sin(T * 6) * 1
    d.polygon([(xx, yy + 4), (xx + 20, yy), (xx + 26, yy + 4), (xx + 20, yy + 7)], fill=C("e")); d.rectangle((xx + 8, yy - 6, xx + 14, yy), fill=C("W")); d.ellipse((xx + 9, yy - 10, xx + 14, yy - 5), fill=C("W"))
def P_bolt(cv, d, x, y, u, T, y1=0):
    if int(T * 10) % 3 == 0: return
    pts = [(x, y1)] + [(x + (5 if j % 2 else -5), y1 + (y - y1) * j / 5) for j in range(1, 5)] + [(x, y)]
    d.line(pts, fill=C("C"), width=2); d.line(pts, fill=C("c"), width=1)
def P_shock(cv, d, x, y, u, T):
    r = 4 + u * 60; d.ellipse((x - r, y - r * 0.35, x + r, y + r * 0.35), outline=C("w")); d.ellipse((x - r * 0.7, y - r * 0.25, x + r * 0.7, y + r * 0.25), outline=C("c"))
def P_cards(cv, d, x, y, u, T):
    for j in range(3): xx = x + j * 10; d.rectangle((xx, y - j * 2, xx + 8, y + 11 - j * 2), fill=C("w"), outline=C("b")); d.point((xx + 4, y + 4 - j * 2), fill=C("r"))
def P_jetflame(cv, d, x, y, u, T):
    for dx in (0, 22):
        h = 4 + int(T * 12) % 3; d.rectangle((x + dx, y, x + dx + 4, y + h), fill=C("F")); d.rectangle((x + dx + 1, y, x + dx + 3, y + h - 2), fill=C("f"))
def P_rope(cv, d, x, y, u, T):
    for j in range(3): d.line((x, y + j * 4, x + 26, y + j * 4 + 1), fill=C("X"), width=1)
def P_sign(cv, d, x, y, u, T, text="SHAWARMA"):
    d.rectangle((x, y, x + 6 * len(text) + 6, y + 11), fill=C("R")); d.text((x + 3, y + 1), text, fill=C("f"))
def P_reactor(cv, d, x, y, u, T):
    r = 12 + int(T * 4) % 2; d.ellipse((x - r - 4, y - r - 4, x + r + 4, y + r + 4), fill=C("e")); d.ellipse((x - r, y - r, x + r, y + r), fill=C("c")); d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=C("C"))
def P_hammer(cv, d, x, y, u, T, spin=0):
    a = T * 12 if spin else 0; hx, hy = x + math.cos(a) * 6 * spin, y + math.sin(a) * 6 * spin
    d.rectangle((hx - 1, hy, hx + 1, hy + 8), fill=C("j")); d.rectangle((hx - 5, hy - 5, hx + 5, hy), fill=C("W"))
def P_text(cv, d, x, y, u, T, text="", col="f"): d.text((x, y), text, fill=C(col))
def P_tablet(cv, d, x, y, u, T): d.rectangle((x, y, x + 40, y + 26), fill=C("B")); d.rectangle((x + 2, y + 2, x + 38, y + 24), fill=C("n")); [d.line((x + 4, y + 6 + j * 5, x + 4 + (int(T * 9) + j * 7) % 30, y + 6 + j * 5), fill=C("C")) for j in range(4)]
def P_scraps(cv, d, x, y, u, T):
    for j in range(6): d.rectangle((x + j * 9, y + (j % 2) * 4, x + j * 9 + 6, y + 4 + (j % 2) * 4), fill=C("eWDKe"[j % 5]))
def P_armor(cv, d, x, y, u, T):     # 동굴에서 만든 투박한 쇠 갑옷 (조각이 하나씩 붙는다)
    n = int(1 + u * 5)
    for j in range(n): d.rectangle((x + 4, y + 30 - j * 6, x + 18, y + 34 - j * 6), fill=C("e" if j % 2 else "W"))
for _n, _f in list(globals().items()):
    if _n.startswith("P_"): L3.PROPS[_n[2:]] = _f

L3.AMB.update({"bg_cave": "dust", "bg_starklab": "lab", "bg_gamma": "lab", "bg_asgard": "stars", "bg_shield": "lab", "bg_village": "day", "bg_germany": "stars",
    "bg_forest": "stars", "bg_forestfall": "stars", "bg_helideck": "day", "bg_bridge": "lab", "bg_cell": "lab", "bg_engine": "lab", "bg_nyc": "city",
    "bg_nycsky": "city", "bg_towertop": "city", "bg_towerin": "lab", "bg_space": "stars", "bg_thanos": "stars", "bg_river": "day", "bg_factory": "lab"})
G, HY = 48, 29          # 서 있는 인물 y, 헐크(큰 틀) y
SPECS = [
 # 1장면 인트로 (0~24초)
 dict(bg="bg_title", a=[[(0, -50, G, "run:cap"), (0.45, 70, G, "run:cap"), (0.5, 70, G, "cap_stand"), (0.6, 70, G, "cap_hero")]], fx=[("tw", 0.6, 86, 36)], sfx=[(0.6, "ting")]),
 dict(bg="bg_icesea", a=[[(0, 60, 34, "lie:cap_sleep"), (0.55, 70, G - 10, "cap_stand"), (0.7, 70, G - 10, "cap_hero")]], fx=[("prop", 0, 0.5, "icebox", 44, 50), ("pow", 0.5, 96, 70, "w"), ("snow",)], sfx=[(0.5, "pop"), (0.7, "ting")]),
 dict(bg="bg_title", a=[[(0, 10, G, "cap_stand")], [(0.2, 192 - 50, G, "walk:irn!"), (0.5, 70, G, "walk:irn!"), (0.55, 70, G, "irn_u!")], [(0.6, 130, HY, "hlk_s!")]],
      fx=[("pow", 0.6, 150, 92, "W")], sfx=[(0.55, "pop"), (0.6, "bonk")]),
 dict(bg="bg_title", a=[[(0, 4, G, "cap_stand")], [(0, 56, G, "irn_s")], [(0, 110, HY, "hlk_s!")]], fx=[("bubble", 0.3, 1, 70, 20, "WHO?"), ("tw", 0.6, 30, 30), ("tw", 0.75, 90, 30)], sfx=[(0.3, "pop")]),
 # 2장면 아이언맨 소개
 dict(bg="bg_starklab", a=[[(0, -50, G, "walk:ton"), (0.4, 70, G, "walk:ton"), (0.45, 70, G, "ton_t"), (0.8, 70, G, "ton_u")]], fx=[("text", 0.15, 1, 120, 14, "TONY STARK", "f")], sfx=[(0.8, "pop")]),
 dict(bg="bg_starklab", a=[[(0, 40, G, "ton_s"), (0.4, 40, G, "ton_t")]], fx=[("prop", 0.3, 1, "tablet", 110, 56), ("tw", 0.55, 130, 50)], sfx=[(0.3, "pop")]),
 dict(bg="bg_cave", a=[[(0, 150, G, "walk:ton!"), (0.4, 80, G, "walk:ton!"), (0.45, 80, G, "ton_s!"), (0.7, 80, G, "ton_t!")]], fx=[("bubble", 0.75, 1, 70, 30, "!")], sfx=[]),
 dict(bg="bg_cave", a=[[(0, 120, G, "ton_s!"), (0.15, 120, G, "ton_t!")]], fx=[("prop", 0, 1, "scraps", 40, 86), ("prop", 0.2, 0.85, "armor", 40, 40), ("pow", 0.3, 50, 60, "W"), ("pow", 0.55, 50, 50, "W"), ("pow", 0.8, 50, 40, "W")],
      sfx=[(0.3, "bonk"), (0.55, "bonk"), (0.8, "ting")]),
 dict(bg="bg_cave", a=[[(0, 120, G, "ton_t!"), (0.5, 120, G, "ton_s!")], [(0.55, 30, G, "irn_s"), (0.7, 30, G - 20, "fly:irn_fly"), (1, 50, -10, "fly:irn_fly")]],
      fx=[("prop", 0.7, 1, "jetflame", 40, 90)], sfx=[(0.7, "power")]),
 dict(bg="bg_nyc", a=[[(0, 20, 30, "fly:irn_fly"), (0.6, 70, G, "irn_s"), (0.75, 70, G, "irn_u")]], fx=[("prop", 0, 0.6, "jetflame", 30, 72), ("tw", 0.78, 86, 40)], sfx=[(0.6, "pop"), (0.75, "ting")]),
 dict(bg="bg_starklab", a=[[(0, 40, G, "irn_s")]], fx=[("prop", 0.2, 1, "reactor", 130, 50), ("tw", 0.4, 140, 36), ("tw", 0.7, 120, 64)], sfx=[(0.2, "power")]),
 # 3장면 헐크 소개
 dict(bg="bg_gamma", a=[[(0, -50, G, "walk:brc"), (0.45, 60, G, "walk:brc"), (0.5, 60, G, "brc_s"), (0.75, 60, G, "brc_t")]], fx=[("text", 0.2, 1, 110, 50, "BRUCE", "g")], sfx=[]),
 dict(bg="bg_gamma", a=[[(0, 60, G, "brc_s"), (0.6, 60, G + 1, "brc_s")]], fx=[("glow", 0.1, 0.6, 96, 25, 6, 30, "g"), ("glow", 0.6, 1, 82, 60, 10, 34, "g")], sfx=[(0.1, "power")]),
 dict(bg="bg_gamma", a=[[(0, 60, G, "brc_s"), (0.15, 50, HY, "hlk_s"), (0.4, 50, HY, "hlk_u")]], fx=[("pow", 0.15, 84, 60, "g"), ("pow", 0.4, 84, 90, "W"), ("prop", 0.6, 1, "scraps", 120, 88)], sfx=[(0.15, "boing"), (0.4, "bonk")]),
 # 4장면 토르 소개
 dict(bg="bg_asgard", a=[[(0, 192 - 50, G, "walk:thr!"), (0.45, 80, G, "walk:thr!"), (0.5, 80, G, "thr_s!"), (0.7, 80, G, "thr_u!")]], fx=[("text", 0.2, 1, 10, 10, "THOR", "f"), ("prop", 0.7, 1, "bolt", 92, 30, 0)], sfx=[(0.7, "power")]),
 dict(bg="bg_asgard", a=[[(0, 80, G, "thr_t!"), (0.5, 80, G, "thr_s!")], [(0.3, 10, G, "lok_s")]], fx=[("tw", 0.2, 82, 40), ("bubble", 0.55, 1, 6, 24, "HEAVY!")], sfx=[(0.2, "ting")]),
 dict(bg="bg_sky", a=[[(0, 10, 60, "fly:thr_u"), (1, 120, 20, "fly:thr_u")]], fx=[("clouds",), ("prop", 0.5, 1, "bolt", 150, 90, 0)], sfx=[(0.5, "power")]),
 # 5장면 블랙 위도우·호크아이
 dict(bg="bg_shield", a=[[(0, -50, G, "walk:wid"), (0.35, 30, G, "walk:wid"), (0.4, 30, G, "wid_u")], [(0.45, 192 - 50, G, "walk:hwk!"), (0.8, 120, G, "walk:hwk!"), (0.85, 120, G, "hwk_s!")]],
      fx=[("proj", 0.88, 1, 118, 66, 40, 20, "ray", 0)], sfx=[(0.4, "pop"), (0.88, "pew")]),
 # 6장면 테서랙트, 쉴드, 로키 등장
 dict(bg="bg_shield", a=[], fx=[("proj", 0, 1, 96, 62, 96, 62, "cube", 0), ("glow", 0.3, 1, 96, 62, 6, 20, "c"), ("text", 0.2, 1, 70, 20, "TESSERACT", "c")], sfx=[(0.3, "power")]),
 dict(bg="bg_shield", a=[[(0, 192 - 50, G, "walk:fury!"), (0.5, 130, G, "walk:fury!"), (0.55, 130, G, "fury_t!")], [(0, 20, G, "slv_s"), (0.6, 20, G, "slv_t")]],
      fx=[("proj", 0, 1, 96, 62, 96, 62, "cube", 0)], sfx=[]),
 dict(bg="bg_shield", a=[[(0, 20, G, "slv_s"), (0.3, 4, G, "slv_u")], [(0.55, 72, G, "lok_s"), (0.75, 72, G, "lok_u")]],
      fx=[("proj", 0, 0.55, 96, 62, 96, 62, "cube", 0), ("glow", 0.1, 0.55, 96, 62, 6, 34, "c"), ("prop", 0.45, 0.6, "portal", 96, 60, 22), ("pow", 0.55, 96, 92, "c")], sfx=[(0.1, "power"), (0.55, "pop")]),
 # 7장면 로키
 dict(bg="bg_asgard", a=[[(0, 40, G, "lok_s"), (0.4, 40, G, "lok_t")], [(0, 120, G, "thr_s!"), (0.5, 120, G, "thr_u!")]], fx=[("bubble", 0.6, 1, 30, 24, "ME TOO!")], sfx=[]),
 dict(bg="bg_shield", a=[[(0, 60, G, "lok_s"), (0.3, 60, G, "lok_u")]], fx=[("glow", 0.3, 1, 80, 34, 4, 14, "c")], sfx=[(0.3, "power")]),
 dict(bg="bg_shield", a=[[(0, 40, G, "lok_t")], [(0, 120, G, "hwk_s!"), (0.5, 120, G, "hwk_u!")]], fx=[("proj", 0.2, 0.5, 70, 40, 128, 60, "ray", 0), ("glow", 0.5, 1, 140, 64, 4, 16, "c")], sfx=[(0.2, "pew"), (0.5, "power")]),
 dict(bg="bg_shield", a=[[(0, 70, G, "lok_s"), (0.35, 70, G, "walk:lok"), (0.6, 96, G, "walk:lok"), (0.64, 96, G, None)], [(0, 150, G, "slv_u!")], [(0.1, 14, G, "hwk_s")]],
      fx=[("proj", 0, 0.62, 96, 62, 96, 62, "cube", 0), ("prop", 0.55, 0.75, "portal", 120, 64, 20), ("tw", 0.66, 120, 60)], sfx=[(0.6, "pop")]),
 dict(bg="bg_germany", a=[[(0, 70, G, "lok_t~"), (0.5, 70, G, "lok_u~")]], fx=[("glow", 0.5, 1, 86, 34, 4, 20, "c"), ("tw", 0.6, 60, 20)], sfx=[(0.5, "power")]),
 dict(bg="bg_space", a=[[(0, 20, G, "chi_s"), (0.3, 80, G, "chi_u")]], fx=[("prop", 0, 1, "bike", 120, 30, 30, 0), ("prop", 0.4, 1, "portal", 150, 30, 20)], sfx=[]),
 dict(bg="bg_nycsky", a=[], fx=[("prop", 0, 1, "portal", 96, 20, 24), ("prop", 0.2, 1, "bike", 80, 20, -60, 40), ("prop", 0.5, 1, "bike", 100, 22, 50, 30)], sfx=[(0.2, "pew"), (0.5, "pew")]),
 # 8장면 어벤져스 계획
 dict(bg="bg_bridge", a=[[(0, 60, G, "fury_s"), (0.4, 60, G, "fury_t")]], fx=[("text", 0.45, 1, 100, 20, "AVENGERS", "f")], sfx=[(0.45, "ting")]),
 dict(bg="bg_bridge", a=[[(0, 0, G, "cap_stand")], [(0.2, 46, G, "irn_s")], [(0.4, 92, G, "thr_s")], [(0.6, 138, G, "wid_s")]], fx=[("pow", 0.2, 70, 92, "W"), ("pow", 0.4, 116, 92, "W"), ("pow", 0.6, 162, 92, "W")], sfx=[(0.2, "pop"), (0.4, "pop"), (0.6, "pop")]),
 dict(bg="bg_village", a=[[(0, -50, G, "walk:wid"), (0.4, 40, G, "walk:wid"), (0.45, 40, G, "wid_t")], [(0, 120, G, "brc_t!"), (0.5, 120, G, "brc_s!")]], fx=[("bubble", 0.6, 1, 110, 24, "OK...")], sfx=[]),
 dict(bg="bg_modern", a=[[(0, 192 - 50, G, "walk:fury!"), (0.4, 110, G, "walk:fury!"), (0.45, 110, G, "fury_t!")], [(0, 20, G, "cap_s"), (0.6, 20, G, "cap_t")]], fx=[("prop", 0.6, 1, "tablet", 70, 30)], sfx=[(0.6, "pop")]),
 # 9장면 독일·숲
 dict(bg="bg_germany", a=[[(0, 120, G, "lok_u!"), (0.5, 120, G, "lok_down!")], [(0.2, -50, G, "run:cap"), (0.45, 20, G, "run:cap"), (0.5, 20, G, "cap_block")], [(0.4, 76, -12, "fly:irn_fly")]],
      fx=[("pow", 0.5, 112, 70), ("stars", 0.55, 1, 140, 50)], sfx=[(0.5, "bonk")]),
 dict(bg="bg_sky", a=[[(0.35, 150, 0, "fly:thr_u!"), (0.6, 80, 30, "thr_smash!")]], fx=[("clouds",), ("prop", 0, 1, "plane", 10, 50), ("prop", 0.3, 0.45, "bolt", 160, 50, 0), ("pow", 0.6, 100, 60, "c")], sfx=[(0.3, "power"), (0.6, "bonk")]),
 dict(bg="bg_forest", a=[[(0, 120, G, "thr_s!")], [(0.3, -50, 10, "fly:irn_fly"), (0.6, 40, G, "irn_blast")]], fx=[("prop", 0.3, 0.6, "jetflame", 0, 50), ("proj", 0.7, 0.9, 74, 66, 116, 66, "ray", 0), ("pow", 0.9, 120, 66, "c")], sfx=[(0.7, "pew"), (0.9, "bonk")]),
 dict(bg="bg_forest", a=[[(0, 120, G, "thr_smash!")], [(0, 50, G, "cap_block")]], fx=[("pow", 0.5, 100, 60, "W"), ("prop", 0.5, 1, "shock", 100, 80)], sfx=[(0.5, "clang")]),
 dict(bg="bg_forestfall", a=[[(0, 120, G, "thr_s!")], [(0, 50, G, "cap_t~"), (0.4, 50, G, "cap_hero")], [(0, 0, G, "irn_s")]], fx=[("prop", 0, 0.4, "shock", 100, 80), ("bubble", 0.5, 1, 40, 24, "STOP!")], sfx=[]),
 dict(bg="bg_forestfall", a=[[(0, 120, G, "thr_s!"), (0.5, 120, G, "thr_t!")], [(0, 60, G, "cap_t~"), (0.4, 60, G, "cap_stand")], [(0, 0, G, "irn_s"), (0.5, 0, G, "irn_t")]], fx=[("bubble", 0.1, 0.4, 70, 24, "LOKI!")], sfx=[]),
 # 10장면 헬리캐리어, 말다툼
 dict(bg="bg_cell", a=[[(0, 72, G - 12, "lok_s"), (0.5, 72, G - 12, "lok_t")]], fx=[("bubble", 0.6, 1, 110, 20, "HEHE")], sfx=[]),
 dict(bg="bg_bridge", a=[[(0, 20, G, "ton_t"), (0.5, 20, G, "ton_s")], [(0, 120, G, "cap_s!"), (0.5, 120, G, "cap_t!")]], fx=[("bubble", 0.1, 0.45, 20, 20, "GRANDPA!"), ("bubble", 0.55, 1, 110, 20, "HMPH!")], sfx=[]),
 dict(bg="bg_bridge", a=[[(0, 20, G, "ton_s"), (0.6, 20, G, "ton_t")], [(0, 120, G, "cap_s!"), (0.3, 120, G, "cap_t!")]], fx=[("tw", 0.65, 40, 30)], sfx=[]),
 dict(bg="bg_bridge", a=[[(0, 20, G, "ton_t~"), (0.5, 20, G, "ton_u~")], [(0, 120, G, "cap_s!")]], fx=[("tw", 0.55, 40, 34)], sfx=[(0.55, "pop")]),
 # 11장면 공격, 헐크, 콜슨
 dict(bg="bg_engine", a=[[(0, 20, G, "hwk_s"), (0.3, 20, G, "hwk_u")]], fx=[("proj", 0.3, 0.55, 50, 64, 130, 50, "ray", 0), ("pow", 0.55, 140, 46, "F"), ("pow", 0.6, 150, 56, "f")], sfx=[(0.3, "pew"), (0.55, "bonk")]),
 dict(bg="bg_bridge", a=[[(0, 80, G, "brc_s"), (0.3, 70, HY, "hlk_s"), (0.6, 70, HY, "hlk_u"), (0.8, 110, HY, "walk:hlk")]], fx=[("pow", 0.3, 100, 60, "g"), ("pow", 0.65, 100, 92, "W"), ("prop", 0.65, 1, "scraps", 20, 88)], sfx=[(0.3, "boing"), (0.65, "bonk")]),
 dict(bg="bg_bridge", a=[[(0, 120, HY, "hlk_u!"), (0.5, 120, HY, "hlk_s!")], [(0.2, -50, G, "run:cap"), (0.45, 50, G, "thr_s")]], fx=[("pow", 0.5, 110, 60, "c"), ("prop", 0.5, 1, "shock", 110, 80)], sfx=[(0.5, "bonk")]),
 dict(bg="bg_engine", a=[[(0, 40, G, "wid_s"), (0.4, 40, G, "wid_u")], [(0, 110, G, "hwk_s!"), (0.45, 110, G, "tum:hwk_s"), (0.6, 120, G, "hwk_t!")]], fx=[("pow", 0.45, 100, 70), ("stars", 0.5, 0.7, 140, 50), ("tw", 0.75, 136, 40)], sfx=[(0.45, "bonk"), (0.75, "ting")]),
 dict(bg="bg_bridge", a=[[(0, 80, G, "lie:col_s")]], fx=[("prop", 0.2, 1, "cards", 120, 80), ("tw", 0.4, 100, 70), ("tw", 0.7, 104, 54)], sfx=[]),
 # 12장면 콜슨의 카드, 다시 힘을 합침
 dict(bg="bg_bridge", a=[[(0, 40, G, "col_t")]], fx=[("prop", 0, 1, "cards", 110, 70), ("tw", 0.5, 120, 66)], sfx=[]),
 dict(bg="bg_bridge", a=[[(0, 10, G, "cap_s")], [(0, 70, G, "irn_s")], [(0, 130, G, "thr_s!")]], fx=[("prop", 0.3, 1, "heart", 96, 30, 0.6)], sfx=[]),
 dict(bg="bg_bridge", a=[[(0, 10, G, "cap_s"), (0.4, 10, G, "cap_hero")], [(0, 70, G, "irn_s"), (0.5, 70, G, "irn_u")], [(0, 130, G, "thr_s!"), (0.6, 130, G, "thr_u!")]], fx=[("tw", 0.45, 26, 34), ("tw", 0.55, 86, 34), ("tw", 0.65, 146, 34)], sfx=[(0.45, "ting"), (0.65, "power")]),
 # 13장면 스타크 타워, 구멍
 dict(bg="bg_towertop", a=[[(0, 60, G - 26, "lok_s"), (0.3, 60, G - 26, "lok_u")]], fx=[("proj", 0, 1, 168, 48, 168, 48, "cube", 0), ("glow", 0.3, 1, 168, 48, 4, 18, "c")], sfx=[(0.3, "power")]),
 dict(bg="bg_nycsky", a=[], fx=[("prop", 0, 1, "portal", 96, 22, 30), ("prop", 0.5, 1, "bike", 70, 24, -50, 40), ("prop", 0.6, 1, "bike", 110, 22, 50, 30), ("prop", 0.7, 1, "bike", 96, 26, 0, 50)], sfx=[(0.5, "pew")]),
 dict(bg="bg_nycsky", a=[], fx=[("prop", 0, 1, "portal", 96, 22, 30), ("prop", 0, 1, "whale", 60, 30, 70)], sfx=[(0.3, "bonk")]),
 # 14장면 뉴욕 대결전
 dict(bg="bg_nyc", a=[[(0, 0, G, "cap_stand")], [(0.15, 46, G, "irn_s")], [(0.3, 92, G, "thr_s")], [(0.45, 138, G, "wid_s")]], fx=[("pow", 0.15, 70, 92, "W"), ("pow", 0.3, 116, 92, "W"), ("pow", 0.45, 162, 92, "W")], sfx=[(0.15, "pop"), (0.3, "pop"), (0.45, "pop")]),
 dict(bg="bg_nyc", a=[[(0, 0, G, "cap_stand"), (0.3, 0, G, "cap_hero")], [(0, 46, G, "irn_s")], [(0, 92, G, "thr_s")], [(0, 138, G, "wid_s"), (0.5, 138, G, "wid_u")]], fx=[("tw", 0.3, 16, 34), ("tw", 0.7, 150, 34)], sfx=[(0.3, "ting")]),
 dict(bg="bg_nyc", a=[[(0, 40, 4, "hwk_s"), (0.4, 40, 4, "hwk_u")], [(0.2, 120, 10, "fly:irn_fly"), (1, 170, 0, "fly:irn_fly")]], fx=[("proj", 0.45, 0.7, 70, 30, 150, 20, "ray", 0), ("prop", 0.2, 1, "jetflame", 130, 50)], sfx=[(0.45, "pew")]),
 dict(bg="bg_nyc", a=[[(0, 20, G, "thr_u")], [(0, 120, G, "wid_s!"), (0.5, 120, G, "wid_u!")]], fx=[("prop", 0.2, 1, "bolt", 32, 30, 0), ("prop", 0.2, 1, "portal", 150, 14, 18)], sfx=[(0.2, "power")]),
 dict(bg="bg_nyc", a=[[(0, 20, G, "cap_t~"), (0.5, 20, G, "cap_s")], [(0, 100, HY, "hlk_s!"), (0.75, 100, HY, "hlk_t!")]], fx=[("bubble", 0.3, 0.7, 10, 20, "SMASH OK!")], sfx=[(0.75, "pop")]),
 dict(bg="bg_nycsky", a=[[(0, 20, HY, "hlk_t~"), (0.5, 20, HY, "hlk_u~")]], fx=[("prop", 0, 0.6, "whale", 90, 30, 0), ("pow", 0.6, 100, 34, "f"), ("stars", 0.65, 1, 120, 30)], sfx=[(0.6, "bonk")]),
 # 15장면 헐크와 로키
 dict(bg="bg_towerin", a=[[(0, 110, G, "lok_t!~"), (0.6, 110, G, "lok_u!")], [(0, 10, HY, "hlk_s")]], fx=[("bubble", 0.2, 0.7, 104, 24, "I AM A GOD!")], sfx=[]),
 dict(bg="bg_towerin", a=[[(0, 10, HY, "hlk_u")], [(0, 110, G, "tum:lok_down"), (0.8, 110, G, "lie:lok_down")]], fx=[("pow", 0.2, 120, 92, "W"), ("pow", 0.45, 130, 92, "W"), ("pow", 0.7, 120, 92, "W")], sfx=[(0.2, "bonk"), (0.45, "bonk"), (0.7, "bonk")]),
 dict(bg="bg_towerin", a=[[(0, 10, HY, "hlk_s"), (0.5, 10, HY, "hlk_t")], [(0, 110, G, "lie:lok_down")]], fx=[("stars", 0, 1, 140, 76), ("bubble", 0.55, 1, 20, 20, "PUNY")], sfx=[]),
 # 16장면 미사일, 토니
 dict(bg="bg_nycsky", a=[], fx=[("prop", 0, 1, "portal", 96, 22, 30), ("proj", 0.3, 1, -20, 60, 140, 40, "ray", 0), ("prop", 0.3, 1, "missile", 10, 70)], sfx=[]),
 dict(bg="bg_nyc", a=[[(0, 80, G, "irn_s"), (0.5, 80, G, "irn_u")]], fx=[("bubble", 0.55, 1, 100, 24, "GO!")], sfx=[(0.5, "power")]),
 dict(bg="bg_nycsky", a=[[(0, 10, 50, "fly:irn_fly"), (1, 130, 0, "fly:irn_fly")]], fx=[("prop", 0, 1, "portal", 150, 20, 26), ("prop", 0, 1, "jetflame", 20, 90)], sfx=[(0.1, "power")]),
 dict(bg="bg_space", a=[[(0, 10, 30, "irn_fly")]], fx=[("proj", 0.1, 0.5, 40, 50, 140, 60, "ray", 0), ("pow", 0.5, 150, 60, "f"), ("pow", 0.55, 140, 54, "F"), ("glow", 0.5, 1, 150, 60, 6, 30, "f")], sfx=[(0.5, "bonk")]),
 dict(bg="bg_nycsky", a=[[(0, 90, 0, "tum:irn_s"), (1, 90, 40, "tum:irn_s")]], fx=[("prop", 0, 0.8, "portal", 96, 22, 30)], sfx=[]),
 dict(bg="bg_nycsky", a=[[(0, 60, 0, "tum:irn_s"), (0.4, 60, 26, "irn_s")], [(0.3, 120, HY, "hlk_u!"), (0.6, 120, HY, "hlk_t!~")]], fx=[("pow", 0.4, 120, 40, "W")], sfx=[(0.4, "bonk")]),
 dict(bg="bg_nyc", a=[[(0, 20, G, "lie:irn_s"), (0.4, 30, G, "irn_s"), (0.7, 30, G, "irn_t")], [(0, 110, HY, "hlk_s!")]], fx=[("bubble", 0.45, 1, 30, 20, "PHEW")], sfx=[(0.4, "pop")]),
 dict(bg="bg_nyc", a=[[(0, 0, G, "cap_s")], [(0, 50, G, "irn_t~")], [(0, 110, HY, "hlk_s!")]], fx=[("prop", 0.2, 1, "sign", 120, 20), ("tw", 0.6, 70, 30)], sfx=[(0.2, "pop")]),
 # 17장면 로키를 데리고 아스가르드로, 어벤져스 탄생
 dict(bg="bg_asgard", a=[[(0, 120, G, "thr_s!")], [(0, 60, G, "lok_s")]], fx=[("prop", 0, 1, "rope", 72, 70), ("proj", 0, 1, 150, 50, 150, 50, "cube", 0)], sfx=[]),
 dict(bg="bg_nyc", a=[[(0, 0, G, "cap_hero")], [(0, 46, G, "irn_u")], [(0, 92, G, "thr_u")], [(0, 138, G, "wid_u")]], fx=[("text", 0.4, 1, 70, 14, "AVENGERS!", "f"), ("tw", 0.45, 20, 30), ("tw", 0.6, 110, 30)], sfx=[(0.4, "ting")]),
 # 18장면 타노스
 dict(bg="bg_space", a=[], fx=[("glow", 0, 1, 150, 60, 6, 30, "v"), ("tw", 0.3, 40, 30), ("tw", 0.6, 90, 60)], sfx=[]),
 dict(bg="bg_thanos", a=[], fx=[("prop", 0.1, 1, "sil", 84, 20, "v"), ("glow", 0.3, 1, 93, 40, 4, 16, "V")], sfx=[(0.3, "power")]),
 dict(bg="bg_thanos", a=[], fx=[("prop", 0, 1, "sil", 84, 20, "v"), ("text", 0.2, 1, 20, 14, "THANOS", "V"), ("bubble", 0.5, 1, 120, 20, "HEH")], sfx=[]),
 # 19장면 과학 한 스푼
 dict(bg="bg_science", a=[[(0, 70, G - 6, "irn_fly"), (0.5, 70, G - 6, "irn_u")]], fx=[("text", 0, 1, 64, 13, "SCIENCE", "f"), ("bubble", 0.55, 1, 120, 40, "?")], sfx=[(0.55, "pop")]),
 dict(bg="bg_river", a=[[(0, 40, G - 10, "jet_s"), (0.5, 40, G - 10, "jet_u")]], fx=[("prop", 0.2, 1, "jetflame", 52, 86)], sfx=[(0.2, "power")]),
 dict(bg="bg_river", a=[[(0, 20, 10, "fly:jet_u"), (1, 130, 4, "fly:jet_u")]], fx=[("prop", 0, 1, "jetflame", 30, 52)], sfx=[]),
 dict(bg="bg_river", a=[[(0, 100, 10, "fly:jet_u"), (0.6, 100, 30, "jet_s")]], fx=[("prop", 0, 0.6, "jetflame", 112, 52), ("text", 0.5, 1, 20, 14, "FUEL LOW", "r")], sfx=[]),
 dict(bg="bg_nyc", a=[[(0, 20, G, "ton_t~"), (0.5, 20, G, "ton_u~")]], fx=[("prop", 0.3, 1, "car", 0, 88)], sfx=[]),
 dict(bg="bg_factory", a=[[(0, 40, G, "exo_s"), (0.4, 40, G, "exo_u")]], fx=[("prop", 0.4, 1, "crate", 52, 20)], sfx=[(0.4, "pop")]),
 dict(bg="bg_factory", a=[[(0, 40, G, "exo_u")], [(0.3, 120, G, "irn_s!"), (0.6, 120, G, "irn_u!")]], fx=[("prop", 0, 1, "crate", 52, 20), ("tw", 0.65, 134, 34)], sfx=[(0.6, "ting")]),
 # 20장면 다음 편 예고
 dict(bg="bg_thanos", a=[], fx=[("prop", 0, 1, "sil", 84, 20, "v"), ("glow", 0.2, 1, 93, 40, 4, 22, "V")], sfx=[(0.2, "power")]),
 dict(bg="bg_space", a=[], fx=[("glow", 0, 1, 96, 54, 4, 26, "v")] + [("tw", 0.1 + j * 0.12, 40 + j * 22, 30 + (j % 2) * 30) for j in range(6)], sfx=[(0.1, "ting")]),
 dict(bg="bg_nyc", a=[[(0, 0, G, "cap_hero")], [(0, 46, G, "irn_u")], [(0, 92, G, "thr_u")], [(0.3, 138, G, "wid_u")]], fx=[("text", 0.2, 1, 60, 14, "INFINITY WAR", "V")], sfx=[(0.3, "pop")]),
]

EP = E.Episode(rec="marvel-04", voice="엉뚱한동화극장_마블 04 어벤져스편.wav", out="엉뚱한동화극장_마블 04 어벤져스 (영상).mp4", layout="long",
               specs=SPECS, label="엉뚱한 동화극장 · 마블 예습 4편 어벤져스")
if __name__ == "__main__":
    E.main(EP)
