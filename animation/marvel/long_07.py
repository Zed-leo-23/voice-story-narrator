"""마블 예습 7편 "로키" 긴 영상 (1920x1080, 608.75초, 85컷). 5·6편과 같은 규칙·엔진.
고정 카메라(줌·팬·흔들림·플래시 없음), 인물 흔들림 없음, 오른쪽 위 로고, 변하는 장면은 정지 단계로.
음성: Release story-marvel-07 녹음 그대로(새 녹음 없음). 영상에는 0.1초짜리 짧은 끽 소리 두 곳(6:38.8, 9:18.5)만
      부드럽게 낮춘 사본 marvel07_voice_soft.wav 를 쓴다.
시간: 컷 안 비율(0~1), "@n"(이 컷 n번째 문장 시작), "@n+0.3"(그 문장의 30% 지점).
    python3 animation/marvel/long_07.py --list | --measure | --preview | --frames 12 300 | (없음: 최종 렌더)
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cutengine as E
from cutengine import L3
import long_04, long_05, long_06
from long_05 import S, alt, resolve, G, HY

C, ease = L3.C, L3.ease
L3.COL.update({"q": "#7fc8a0", "Q": "#4c8c74"})
def P_timeline(cv, d, x, y, u, T, n=0, cut=-1, w=170):
    """시간의 강: 초록 한 줄 + 가지 n개 (cut 번째 가지는 싹둑 잘린 모습)."""
    d.line((x, y, x + w, y), fill=C("g"), width=2)
    for j in range(n):
        bx = x + 20 + j * (w - 30) / max(1, n); up = -1 if j % 2 else 1; ln = 18 if j != cut else 7
        d.line((bx, y, bx + 12, y - up * ln), fill=C("g" if j != cut else "G"), width=2)
        if j == cut: d.line((bx + 8, y - up * 9 - 4, bx + 14, y - up * 9 + 4), fill=C("o"), width=2)
def P_door(cv, d, x, y, u, T, h=50):
    d.rectangle((x, y, x + 26, y + h), fill=C("O"), outline=C("o")); d.rectangle((x + 4, y + 4, x + 22, y + h - 4), fill=C("#fff3d8"))
    for j in range(3): r = 4 + ((T * 10 + j * 5) % 14); d.ellipse((x + 13 - r, y + h / 2 - r, x + 13 + r, y + h / 2 + r), outline=C("o"))
def P_minutes(cv, d, x, y, u, T):
    d.ellipse((x - 10, y - 10, x + 10, y + 10), fill=C("O"), outline=C("o")); d.point((x - 4, y - 2), fill=C("k")); d.point((x + 4, y - 2), fill=C("k")); d.arc((x - 5, y, x + 5, y + 6), 0, 180, fill=C("k"))
    d.line((x, y, x, y - 6), fill=C("k")); d.line((x, y, x + 4 + int(T * 2) % 2, y), fill=C("k")); d.line((x - 4, y + 10, x - 6, y + 16), fill=C("o")); d.line((x + 4, y + 10, x + 6, y + 16), fill=C("o"))
def P_screen(cv, d, x, y, u, T, mood=0):
    d.rectangle((x, y, x + 50, y + 34), fill=C("d"), outline=C("e")); d.rectangle((x + 3, y + 3, x + 47, y + 31), fill=C("#3a3050" if mood else "n"))
    for j in range(3): d.ellipse((x + 8 + j * 13, y + 12, x + 14 + j * 13, y + 18), fill=C("G" if j == 1 else "e")); d.rectangle((x + 8 + j * 13, y + 18, x + 14 + j * 13, y + 26), fill=C("e"))
    if mood: d.point((x + 24, y + 9), fill=C("c"))
def P_photo(cv, d, x, y, u, T):
    d.rectangle((x, y, x + 34, y + 22), fill=C("w"), outline=C("k")); d.rectangle((x + 3, y + 3, x + 31, y + 19), fill=C("n")); d.polygon([(x + 8, y + 14), (x + 24, y + 12), (x + 26, y + 16), (x + 10, y + 17)], fill=C("r")); d.line((x + 3, y + 17, x + 31, y + 17), fill=C("w"))
def P_keepers(cv, d, x, y, u, T, robot=0):
    for j in range(3):
        cx = x + j * 30; d.polygon([(cx - 10, y + 40), (cx - 6, y + 8), (cx + 6, y + 8), (cx + 10, y + 40)], fill=C("y" if not robot else "e"), outline=C("k"))
        d.ellipse((cx - 7, y - 4, cx + 7, y + 10), fill=C("t" if not robot else "W"), outline=C("k"))
        if robot: d.rectangle((cx - 4, y + 1, cx - 2, y + 3), fill=C("r")); d.rectangle((cx + 2, y + 1, cx + 4, y + 3), fill=C("r")); d.line((cx, y - 4, cx, y - 9), fill=C("k")); d.point((cx, y - 10), fill=C("f"))
        else: d.point((cx - 3, y + 2), fill=C("k")); d.point((cx + 3, y + 2), fill=C("k"))
def P_threads(cv, d, x, y, u, T, n=7, hold=0, broken=0):
    for j in range(n):
        xx = x + j * 8
        if broken and j % 2: d.line((xx, 0, xx + (int(T * 8 + j) % 3) - 1, y - 20), fill=C("g")); d.line((xx + 2, y - 8, xx, y), fill=C("g"))
        else: d.line((xx, 0, xx if not hold else x + n * 4, y), fill=C(("q", "g", "C")[(int(T * 3) + j) % 3] if hold else ("g" if (int(T * 3) + j) % 3 else "q")), width=1)   # 실이 차례로 반짝
def P_tree(cv, d, x, y, u, T, grow=1.0):
    h = 90 * grow; d.line((x, y, x, y - h), fill=C("g"), width=3)
    for j in range(int(9 * grow)):
        a = -math.pi / 2 + (j - 4) * 0.33; ln = 26 + (j % 3) * 10; ex, ey = x + math.cos(a) * ln, y - h * 0.55 + math.sin(a) * ln
        d.line((x, y - h * 0.5, ex, ey), fill=C("g"), width=2); d.ellipse((ex - 3, ey - 3, ex + 3, ey + 3), fill=C("bygrvo"[j % 6]), outline=C("q"))
        if (int(T * 3) + j) % 3 == 0: d.ellipse((ex - 6, ey - 6, ex + 6, ey + 6), outline=C("C"))      # 우주 열매가 차례로 반짝
def P_rings(cv, d, x, y, u, T, n=6, mark=-1):
    for j in range(n, 0, -1):
        r = 4 + j * 5; d.ellipse((x - r, y - r * 0.8, x + r, y + r * 0.8), fill=C("x" if j % 2 else "X"), outline=C("J"))
        if j == mark: d.ellipse((x - r, y - r * 0.8, x + r, y + r * 0.8), outline=C("f"))
    d.point((x, y), fill=C("J"))
def P_stump(cv, d, x, y, u, T):
    d.rectangle((x, y, x + 30, y + 16), fill=C("j"), outline=C("k")); d.ellipse((x, y - 6, x + 30, y + 6), fill=C("x"), outline=C("k"))
    for j in range(3): d.ellipse((x + 4 + j * 4, y - 4 + j, x + 26 - j * 4, y + 4 - j), outline=C("J"))
def P_storm(cv, d, x, y, u, T):
    for j in range(6): cx = x + j * 14 + math.sin(T * 2 + j) * 3; d.ellipse((cx - 12, y - 8 + (j % 2) * 6, cx + 12, y + 8 + (j % 2) * 6), fill=C("u" if j % 2 else "U"))
    if int(T * 3) % 3 == 0: d.line((x + 30, y + 10, x + 26, y + 22, x + 32, y + 30), fill=C("c"), width=2)
def P_meteors(cv, d, x, y, u, T):
    for j in range(4): mx = (x + j * 37 + T * 30) % 200 - 10; my = (y + j * 13 + T * 20) % 60; d.line((mx, my, mx - 6, my - 4), fill=C("o")); d.point((mx, my), fill=C("f"))
def P_crown(cv, d, x, y, u, T): d.line((x, y, x + 6, y - 10), fill=C("Y"), width=2); d.point((x + 6, y - 10), fill=C("f"))
def P_bulb(cv, d, x, y, u, T): d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=C("f")); d.rectangle((x - 2, y + 5, x + 2, y + 8), fill=C("e"))
def P_heartgreen(cv, d, x, y, u, T): d.ellipse((x - 5, y - 3, x, y + 2), fill=C("g")); d.ellipse((x, y - 3, x + 5, y + 2), fill=C("g")); d.polygon([(x - 5, y), (x + 5, y), (x, y + 7)], fill=C("g"))
for _n, _f in list(globals().items()):
    if _n.startswith("P_"): L3.PROPS[_n[2:]] = _f
L3.AMB.update({"bg_tva": "dust", "bg_desert": "day", "bg_lamentis": "stars", "bg_void": "stars", "bg_citadel": "stars", "bg_loom": "lab", "bg_endtime": "stars", "bg_park": "day"})

SPECS = [
 # ---- 1장면 인트로
 S("bg_title", [[(0, -50, G, "walk:lok"), (0.3, 70, G, "walk:lok"), (0.35, 70, G, "lok_u")] + alt(70, G, ["lok_t~", "lok_u~"], "@2", 1, 4)], [("text", "@1", 1, 80, 14, "LOKI", "g"), ("tw", "@1", 96, 30)], [(0.35, "pop"), ("@1", "ting")]),
 S("bg_nyc", [[(0, 20, G, "lok_t"), (0.4, 20, G, "lok_u")], [(0.5, 120, HY, "hlk_u!"), (0.65, 130, HY, "hlk_t!")]], [("pow", 0.55, 60, 60, "W"), ("stars", 0.6, 1, 46, 30)], [(0.55, "bonk")]),
 S("bg_title", [[(0, 70, G, "lok_s")] + alt(70, G, ["lok_s", "lok_t"], 0.2, 1, 4)], [("text", 0, "@1", 70, 14, "STAR: LOKI", "g"), ("text", "@1", 1, 60, 14, "NEXT MOVIE...", "f")], [(0.05, "ting")]),
 S("bg_space", [[(0, 30, G, "lok_s")]], [("prop", 0, "@1", "timeline", 10, 60, 0), ("prop", "@1", 1, "timeline", 10, 60, 6), ("text", "@1", 1, 80, 14, "MULTIVERSE", "V"), ("prop", "@2", 1, "bulb", 96, 40)], [("@1", "power"), ("@2", "ting")]),
 # ---- 2장면 테서랙트를 들고 사라진 로키
 S("bg_nyc", [[(0, 20, G, "cap_s")], [(0, 74, G, "irn_s")], [(0, 128, G, "ant_s!")]], [("text", 0, "@1", 60, 14, "2012", "f"), ("tw", "@1", 96, 30)], [(0.05, "power")]),
 S("bg_nyc", [[(0, 20, G, "irn_s"), (0.4, 20, G, "irn_t")], [(0, 120, G, "lok_s!")]], [("proj", 0.2, 0.55, 40, 60, 90, 88, "cube", 14), ("proj", 0.55, 1, 90, 88, 90, 88, "cube", 0)], [(0.55, "bonk")]),
 S("bg_nyc", [[(0, 110, G, "lok_s!"), (0.35, 96, G, "lok_u!"), ("@0+0.6", 96, G, "dust3:lok_s!")]], [("proj", 0, 0.35, 90, 88, 112, 60, "cube", 0), ("pow", "@0+0.6", 120, 60, "c"), ("glow", "@0+0.6", 1, 120, 60, 6, 20, "c")], [("@0+0.6", "power")]),
 S("bg_desert", [[(0, 70, G, "lok_s"), ("@1", 70, G, "lok_u")]], [("proj", 0, 1, 100, 54, 100, 54, "cube", 0), ("text", 0, "@1", 40, 14, "DESERT", "J")], [(0.05, "pop")]),
 S("bg_desert", [alt(70, G, ["lok_u~", "lok_t~"], 0, "@2", 4) + [("@2", 70, G, "lok_s")]], [("text", "@1", "@2", 30, 14, "FREE!", "g"), ("prop", "@2", 1, "door", 150, 44)], [("@1", "ting"), ("@2", "power")]),
 S("bg_desert", [[(0, 60, G, "lok_s"), ("@1", 60, G, "lok_u"), ("@1+0.5", 70, 60, "tum:lok_s"), ("@1+0.8", 70, 60, "lie:lok_down")], [(0, 160, G, "mnt_s!"), (0.15, 136, G, "mnt_t!")]],
   [("prop", 0, 0.6, "door", 160, 44), ("pow", "@1+0.4", 90, 60, "o"), ("stars", "@1+0.8", 1, 80, 40)], [(0.15, "pop"), ("@1+0.4", "bonk")]),
 # ---- 3장면 시간 관리국
 S("bg_tva", [[(0, 70, G, "lkt_s")]], [("text", 0.2, 1, 120, 14, "TIME VARIANCE", "O"), ("prop", 0.2, 1, "minutes", 150, 50)], [(0.2, "ting")]),
 S("bg_tva", [[(0, 20, G, "mob_t~"), ("@1", 20, G, "mob_s")]], [("prop", 0, 1, "timeline", 60, 50, 0, -1, 120)], [(0.1, "pop")]),
 S("bg_tva", [[(0, 20, G, "mob_t")]], [("prop", 0, 0.4, "timeline", 60, 50, 0, -1, 120), ("prop", 0.4, 1, "timeline", 60, 50, 1, -1, 120), ("text", 0.4, 1, 100, 70, "BRANCH!", "o")], [(0.4, "pop")]),
 S("bg_tva", [[(0, 20, G, "mnt_s"), (0.3, 20, G, "mnt_t")]], [("prop", 0, 0.4, "timeline", 60, 50, 1, -1, 120), ("prop", 0.4, "@1", "timeline", 60, 50, 1, 0, 120), ("prop", "@1", 1, "timeline", 60, 50, 0, -1, 120)], [(0.4, "clang")]),
 S("bg_tva", [[(0, 20, G, "mob_t"), ("@1", 20, G, "mob_s")], [("@1", 120, G, "lkt_s!")]], [("text", 0, "@1", 90, 14, "VARIANT", "r"), ("proj", "@1", 1, 150, 40, 150, 40, "cube", 0)], [(0.05, "pop"), ("@1", "pop")]),
 S("bg_tva", [[(0, 80, G, "lkt_s")]], [("text", 0.1, 1, 70, 14, "VARIANT: LOKI", "r"), ("prop", 0.2, 1, "minutes", 30, 40)], [(0.1, "ting")]),
 # ---- 4장면 이상한 시간 관리국
 S("bg_tva", [[(0, 60, G, "lkt_s"), ("@1", 60, G, "lkt_u"), ("@1+0.5", 60, G, "lkt_s")]], [("bubble", "@1+0.5", 1, 90, 24, "NO MAGIC?"), ("tw", "@1", 74, 30)], [("@1", "pop"), ("@1+0.5", "boing")]),
 S("bg_tva", [[(0, 30, G, "lkt_t")]], [("prop", 0, 1, "crate", 110, 74), ("prop", 0.3, 1, "stones", 100, 64, 6), ("text", 0.5, 1, 100, 40, "PAPERWEIGHT", "W")], [(0.3, "ting")]),
 S("bg_tva", [[(0, 30, G, "lkt_s"), ("@1", 30, G, "lkt_t")]], [("prop", 0, 1, "stones", 100, 64, 6), ("text", "@1", 1, 90, 30, "SO SMALL...", "c")], [("@1", "boing")]),
 # ---- 5장면 모비우스
 S("bg_tva", [[(0, 120, G, "lkt_s!")], [(0, -50, G, "walk:mob"), (0.35, 30, G, "walk:mob"), (0.4, 30, G, "mob_t")]], [("text", "@1", 1, 50, 14, "MOBIUS", "f")], [(0.4, "pop")]),
 S("bg_tva", [[(0, 20, G, "mob_t"), ("@1", 20, G, "mob_u")], [(0, 120, G, "lkt_s!")]], [("prop", "@1", 1, "photo", 70, 30), ("prop", 0, "@1", "minutes", 90, 40)], [("@1", "ting")]),
 S("bg_tva", [alt(20, G, ["mob_t~", "mob_u~"], 0, 1, 3), [(0, 120, G, "lkt_s!")]], [("bubble", 0.2, 1, 70, 20, "HELP ME")], [(0.2, "pop")]),
 S("bg_tva", [alt(20, G, ["mob_t~", "mob_s~"], 0, 1, 4), [(0, 120, G, "lkt_s!")]], [("prop", 0.2, 1, "screen", 60, 24, 0), ("text", 0.2, 1, 64, 62, "DANGER", "r")], [(0.2, "pop")]),
 S("bg_tva", [[(0, 20, G, "mob_t~"), ("@1", 20, G, "mob_s")], [(0, 120, G, "lkt_s!"), ("@1", 120, G, "lkt_u!"), ("@2", 120, G, "lkt_t!")]], [("text", 0, "@1", 70, 14, "ANOTHER LOKI", "r"), ("bubble", "@2", 1, 90, 24, "ME?!")], [("@1", "boing")]),
 # ---- 6장면 로키의 미래 영상
 S("bg_tva", [[(0, 20, G, "mob_t")], [(0, 130, G, "lkt_s!")]], [("prop", 0.1, 1, "screen", 70, 24, 0)], [(0.1, "pop")]),
 S("bg_tva", [[(0, 130, G, "lkt_s!")]], [("prop", 0, 1, "screen", 50, 20, 1), ("text", "@1", 1, 50, 60, "ALONE", "W")], []),
 S("bg_tva", [[(0, 80, G, "lkt_s"), ("@2", 80, G, "lkt_t")]], [("prop", "@1", 1, "tear", 104, 26), ("bubble", "@2", 1, 110, 20, "WHY?")], [("@2", "pop")]),
 S("bg_tva", [[(0, 80, G, "lkt_t"), ("@1", 80, G, "lkt_s")]], [("prop", 0, "@1", "heartgreen", 120, 30), ("tw", "@1", 104, 26)], [("@1", "ting")]),
 # ---- 7장면 실비
 S("bg_lamentis", [[(0, -50, G, "walk:lkt"), (0.4, 10, G, "walk:lkt"), (0.45, 10, G, "lkt_s")], [(0, 230, G, "walk:mob!"), (0.45, 110, G, "walk:mob!"), (0.5, 110, G, "mob_s!")]], [("prop", "@1", 1, "door", 160, 30)], [("@1", "pop")]),
 S("bg_lamentis", [[(0, 10, G, "lkt_s"), ("@1", 10, G, "lkt_u")], [(0, 120, G, "syl_s!"), ("@1", 120, G, "syl_u!")]], [("text", "@1", 1, 100, 14, "SYLVIE", "y"), ("prop", "@2", 1, "crown", 150, 40)], [("@1", "ting")]),
 S("bg_void", [[(0, 70, G, "syl_t")] + alt(70, G, ["syl_t", "syl_s"], 0.3, 1, 4)], [("prop", 0, 1, "timeline", 10, 30, 3, 1, 170), ("prop", 0.3, 1, "door", 150, 44)], [(0.3, "power")]),
 S("bg_lamentis", [[(0, 20, G, "syl_t"), ("@1", 20, G, "syl_s")], [("@1", 130, G, "lkt_s!")]], [("prop", 0, "@1", "keepers", 120, 50), ("bubble", "@1", 1, 60, 20, "?")], [(0.05, "clang")]),
 S("bg_lamentis", [[(0, 20, G, "lkt_s"), (0.5, 20, G, "lkt_t")], [(0, 110, G, "syl_s!"), (0.5, 110, G, "syl_t!")]], [("prop", 0, 1, "meteors", 0, 0), ("prop", 0.5, 1, "heartgreen", 86, 24)], [(0.5, "ting")]),
 # ---- 8장면 놀라운 비밀
 S("bg_tva", [[(0, 20, G, "lkt_s"), ("@1", 20, G, "lkt_u")], [(0, 120, G, "syl_s!")]], [("prop", "@1", 1, "bulb", 70, 30), ("text", "@1", 1, 100, 14, "TVA WORKERS?", "O")], [("@1", "ting")]),
 S("bg_tva", [[(0, 20, G, "mnt_s")], [(0, 74, G, "mob_s")], [(0, 128, G, "mnt_s!")]], [("text", "@1", 1, 60, 14, "VARIANTS TOO", "r"), ("prop", "@2", 1, "zz", 96, 30)], [("@1", "pop")]),
 S("bg_tva", [[(0, 60, G, "mob_s"), ("@1", 60, G, "mob_t")]], [("prop", "@1", 1, "keepers", 120, 46, 0)], [("@1", "clang")]),
 S("bg_tva", [[(0, 20, G, "syl_s"), ("@0+0.5", 20, G, "syl_u")]], [("prop", 0, "@0+0.5", "keepers", 100, 46, 0), ("prop", "@0+0.5", 1, "keepers", 100, 46, 1), ("text", "@0+0.5", "@1", 90, 14, "ROBOTS!", "r"), ("bubble", "@1", 1, 90, 14, "WHO?")],
   [("@0+0.5", "boing"), ("@1", "pop")]),
 # ---- 9장면 시간이 끝나는 공터와 로키들
 S("bg_void", [[(0, 70, -10, "fly:lkt_s"), (0.5, 70, G, "lkt_s"), ("@1", 70, G, "lkt_u")]], [("prop", 0, 1, "storm", 100, 20), ("text", "@1", 1, 20, 14, "THE VOID", "V")], [(0.5, "bonk")]),
 S("bg_void", [[(0, 10, G, "lkt_s"), ("@1", 10, G, "lkt_u")], [("@1", 120, G, "olk_s!")]], [("text", "@1", 1, 90, 14, "LOKIS!", "g")], [("@1", "pop")]),
 S("bg_void", [[(0, 0, G, "olk_s")], [(0.2, 60, G, "klk_s"), (0.5, 60, G, "klk_u")], [("@1", 120, G, "gtr_s!"), ("@1+0.5", 120, G, "gtr_w!")]], [("text", "@1", 1, 110, 30, "!", "f")], [(0.2, "pop"), ("@1", "ting")]),
 S("bg_void", alt(110, G, ["gtr_s!", "gtr_w!"], 0, 1, 6) + [], [("bubble", 0.3, 1, 90, 30, "...")] if False else [("prop", 0.3, 1, "heartgreen", 140, 30)], [(0.3, "pop")])
   if False else S("bg_void", [alt(110, G, ["gtr_s!", "gtr_w!"], 0, 1, 6), [(0, 30, G, "klk_t")]], [("prop", 0.3, 1, "heartgreen", 140, 30)], [(0.3, "pop")]),
 S("bg_void", [[(0, 0, G, "olk_s"), (0.3, 0, G, "olk_u")], [(0, 46, G, "lkt_s"), (0.3, 46, G, "lkt_u")], [(0, 92, G, "klk_s"), (0.3, 92, G, "klk_u")], [(0, 132, G, "gtr_s!"), ("@2", 132, G, "gtr_w!")]],
   [("prop", 0, 0.4, "storm", 60, 10), ("pow", 0.3, 96, 30, "f"), ("text", "@2", 1, 40, 14, "ALL LOKI", "g")], [(0.3, "power"), ("@2", "ting")]),
 # ---- 10장면 시간 끝의 성과 머무는 자
 S("bg_citadel", [[(0, 10, G, "lkt_s")], [(0, 56, G, "syl_s")]], [("text", 0.1, 1, 120, 60, "END OF TIME", "c")], [(0.1, "ting")]),
 S("bg_citadel", [[(0, 10, G, "lkt_s")], [(0, 56, G, "syl_s")], [("@1", 130, G, "hwr_s!"), ("@1+0.4", 130, G, "hwr_t!")]], [("prop", "@1", 1, "minutes", 100, 30)], [("@1", "pop")]),
 S("bg_citadel", [alt(100, G, ["hwr_t~", "hwr_s~"], 0, 1, 4)], [("text", 0, "@1", 20, 14, "HE WHO REMAINS", "v"), ("prop", "@1", 1, "clock", 40, 50)], [(0.05, "ting")]),
 S("bg_space", [[(0, 10, G, "hwr_t")]], [("prop", 0, 1, "planet", 80, 40, "b"), ("prop", "@1", 1, "planet", 130, 30, "u"), ("prop", "@1", 1, "planet", 160, 60, "r")], [("@1", "pop")]),
 S("bg_space", [[(0, 10, G, "hwr_t")]], [("prop", 0, 1, "planet", 80, 40, "b"), ("prop", 0, 1, "planet", 130, 30, "u"), ("pow", 0.3, 106, 36, "r"), ("pow", 0.6, 140, 50, "f"), ("text", 0.3, 1, 90, 80, "WAR", "r")], [(0.3, "bonk"), (0.6, "bonk")]),
 S("bg_citadel", [[(0, 110, G, "hwr_t!")]], [("prop", 0, 0.5, "timeline", 10, 50, 5, -1, 90), ("prop", 0.5, 1, "timeline", 10, 50, 0, -1, 90)], [(0.5, "clang")]),
 S("bg_citadel", [[(0, 110, G, "hwr_s!")], [("@1", 10, G, "lkt_s"), ("@1+0.4", 10, G, "lkt_t")]], [("text", 0, "@1", 20, 14, "TVA", "O"), ("bubble", "@1+0.4", 1, 30, 20, "HMM...")], [(0.05, "ting")]),
 S("bg_citadel", [[(0, 10, G, "lkt_t~"), ("@1", 10, G, "lkt_s")], [(0, 60, G, "syl_s"), ("@1", 60, G, "syl_u"), ("@2+0.3", 60, G, "syl_t")], [(0, 130, G, "hwr_s!"), ("@2+0.3", 135, 60, "tum:hwr_s"), ("@2+0.6", 135, 60, "lie:hwr_s")]],
   [("pow", "@2+0.3", 120, 60, "W"), ("stars", "@2+0.6", 1, 150, 40)], [("@2+0.3", "bonk")]),
 S("bg_endtime", [[(0, 70, G, "syl_s")]], [("prop", 0, "@1", "timeline", 10, 40, 3), ("prop", "@1", 1, "timeline", 10, 40, 9), ("prop", "@1", 1, "timeline", 10, 70, 7)], [(0.1, "power"), ("@1", "ting")]),
 S("bg_endtime", [], [("prop", 0, 1, "timeline", 10, 30, 9), ("prop", 0, 1, "timeline", 10, 55, 8), ("prop", 0.3, 1, "timeline", 10, 80, 9), ("text", 0.2, 1, 60, 14, "MULTIVERSE", "V")], [(0.2, "ting")]),
 S("bg_endtime", [[(0, 30, G, "hwr_s"), (0.5, 30, G, "hwr_t")], [(0.5, 120, G, "hwr_s!")]], [("text", 0.6, 1, 60, 14, "CONQUERORS", "r"), ("prop", 0, 1, "timeline", 10, 30, 9)], [(0.5, "power")]),
 S("bg_endtime", [[(0, 70, G, "lkt_s"), ("@1", 70, G, "lkt_t")]], [("prop", 0, 1, "storm", 40, 20), ("text", "@1", 1, 60, 70, "DANGER!", "r")], [("@1", "boing")]),
 # ---- 11장면 오비와 시간 직조기
 S("bg_tva", [[(0, 10, G, "lkt_s")], [("@1", 120, G, "mob_s!")]], [("prop", 0, 1, "timeline", 60, 30, 6, -1, 120), ("text", 0.1, "@1", 40, 14, "MESS!", "r")], [(0.1, "boing")]),
 S("bg_tva", [[(0, 10, G, "lkt_s")], [(0, 70, G, "mob_s")], [(0.2, 130, G, "obi_s!"), (0.5, 130, G, "obi_t!")]], [("text", 0.2, 1, 120, 14, "O.B.", "O")], [(0.2, "pop")]),
 S("bg_tva", [[(0, 70, G, "obi_t"), ("@1", 70, G, "obi_u")]], [("prop", "@1", 1, "bulb", 100, 26), ("prop", 0, 1, "crate", 130, 74)], [("@1", "ting")]),
 S("bg_loom", [[(0, 10, G, "lkt_s"), ("@1", 10, G, "lkt_u")]], [("text", 0, 1, 4, 14, "TEMPORAL LOOM", "g"), ("prop", "@1", 1, "threads", 80, 80, 1, 1)], [(0.1, "power")]),
 S("bg_loom", [[(0, 10, G, "lkt_s")], [(0, 150, G, "obi_s!")]], [("prop", 0, 1, "threads", 60, 80, 9, 0, 1), ("pow", 0.3, 96, 40, "g"), ("pow", 0.6, 90, 30, "f"), ("prop", 0.3, 1, "puff", 96, 30)], [(0.3, "bonk"), (0.6, "bonk")]),
 # ---- 12장면 시간 미끄러짐
 S("bg_tva", [[(0, 30, G, "lkt_s"), ("@1", 30, G, "lkt_u"), ("@1+0.25", 120, G, "lkt_s"), ("@1+0.5", 60, G, "lkt_u"), ("@1+0.75", 140, G, "lkt_s")]], [("prop", "@1", 1, "clock", 100, 30)], [("@1", "pow") if False else ("@1", "power"), ("@1+0.25", "pop"), ("@1+0.5", "pop"), ("@1+0.75", "pop")]),
 S("bg_tva", [[(0, 70, G, "lkt_t"), ("@1", 70, G, "lkt_u")]], [("prop", 0, 1, "clock", 140, 30), ("text", "@1", 1, 20, 14, "PAST <> FUTURE", "c")], [("@1", "ting")]),
 S("bg_tva", [alt(70, G, ["lkt_u", "lkt_s", "lkt_t"], 0, 1, 6)], [("prop", 0, 1, "clock", 140, 30), ("text", "@1", 1, 20, 14, "x1000", "f")], [("@1", "pop")]),
 S("bg_loom", [[(0, 10, G, "lkt_s"), ("@1", 10, G, "lkt_t")]], [("prop", 0, 1, "threads", 60, 80, 9, 0, 1), ("prop", "@1", 1, "bulb", 40, 26)], [("@1", "ting")]),
 S("bg_loom", [[(0, 10, G, "lkt_u")]], [("prop", 0, 1, "threads", 60, 80, 9, 0, 1), ("text", 0.3, 1, 110, 14, "HOLD IT", "g")], [(0.3, "power")]),
 # ---- 13장면 로키가 실을 붙잡다
 S("bg_endtime", [[(0, -50, G, "walk:lkg"), (0.55, 70, G, "walk:lkg"), (0.6, 70, G, "lkg_s"), ("@1", 70, G, "lkg_u")]], [("prop", 0, 1, "threads", 40, 70, 12, 0, 1)], [("@1", "power")]),
 S("bg_endtime", [[(0, 70, G, "lkg_u")]], [("prop", 0, 0.5, "threads", 40, 70, 12, 0, 1), ("prop", 0.5, 1, "threads", 40, 70, 12, 1, 0)], [(0.5, "ting")]),
 S("bg_endtime", [[(0, 70, G, "lkg_u")]], [("prop", 0, 1, "threads", 40, 70, 12, 1, 0), ("glow", 0.2, 1, 96, 50, 6, 20, "g"), ("prop", 0.5, 1, "heartgreen", 96, 24)], [(0.2, "power")]),
 S("bg_endtime", [[(0, 70, G, "walk:lkg"), ("@0+0.5", 80, G, "walk:lkg"), ("@1", 80, G, "lkg_sit")]], [("prop", 0, 1, "threads", 60, 70, 8, 1, 0)], [("@1", "clang")]),
 S("bg_endtime", [[(0, 80, G, "lkg_sit")]], [("prop", 0, "@1", "tree", 96, 96, 0.4), ("prop", "@1", "@2", "tree", 96, 96, 0.75), ("prop", "@2", 1, "tree", 96, 96, 1.0), ("text", "@2", 1, 20, 14, "YGGDRASIL", "g")],
   [(0.05, "power"), ("@1", "power"), ("@2", "ting")]),
 # ---- 14장면 진짜 히어로
 S("bg_asgard", [[(0, 70, G, "lok_s"), ("@1", 70, G, "lok_u")]], [("prop", "@1", 1, "crown", 104, 30), ("text", 0.1, 1, 20, 14, "KING?", "y")], [("@1", "pop")]),
 S("bg_endtime", [[(0, 80, G, "lkg_sit")]], [("prop", 0, 1, "tree", 96, 96, 1.0), ("text", 0.2, 1, 20, 14, "NOT TO RULE", "c")], [(0.2, "ting")]),
 S("bg_endtime", [[(0, 80, G, "lkg_sit")]], [("prop", 0, 1, "tree", 96, 96, 1.0), ("prop", "@1", 1, "heartgreen", 140, 30), ("text", "@1", 1, 20, 14, "HERO", "f")], [("@1", "ting")]),
 S("bg_park", [[(0, 20, G, "mob_s"), (0.5, 20, G, "mob_t")], [(0.2, 90, G, "mgn_u")], [(0.4, 120, G, "klk_u")]], [("prop", 0.3, 1, "heart2", 100, 30)], [(0.3, "pop")]),
 S("bg_endtime", [[(0, 80, G, "lkg_sit")]], [("prop", 0, 1, "tree", 96, 96, 1.0), ("tw", "@1", 60, 40), ("tw", "@1+0.4", 130, 30)], [("@1", "ting")]),
 # ---- 15장면 과학 한 스푼: 나이테
 S("bg_science", [[(0, 30, G, "lkg_s"), ("@1", 30, G, "lkg_u")]], [("text", 0, 1, 64, 13, "SCIENCE", "f"), ("prop", "@1", 1, "tree", 140, 96, 0.6)], [(0.05, "ting"), ("@1", "pop")]),
 S("bg_field", [], [("prop", 0, "@1", "stump", 80, 74), ("prop", "@1", 1, "rings", 96, 60, 6)], [("@1", "pop")]),
 S("bg_field", [], [("prop", 0, 1, "rings", 96, 60, 6), ("text", "@1", 1, 20, 20, "SPRING-SUMMER: WIDE", "f")], [("@1", "pop")]),
 S("bg_field", [], [("prop", 0, 1, "rings", 96, 60, 6, 3), ("text", 0, 1, 20, 20, "FALL-WINTER: THIN", "c"), ("text", "@1", 1, 120, 80, "= 1 YEAR", "f")], [("@1", "ting")]),
 S("bg_field", [[("@1", 20, G, "irn_t~")]], [("prop", 0, 1, "rings", 110, 60, 6), ("text", 0, "@1", 20, 20, "COUNT!", "f")], [(0.1, "pop")]),
 S("bg_field", [alt(20, G, ["irn_t~", "irn_u~"], 0, 1, 4)], [("prop", 0, 1, "stump", 110, 74), ("prop", 0.4, 1, "mgn_s", 150, 60) if False else ("tw", 0.4, 124, 60)], [(0.4, "pop")]),
 S("bg_field", [], [("prop", 0, 1, "rings", 96, 60, 6), ("text", "@1", "@2", 20, 20, "RAIN: WIDE", "c"), ("text", "@2", 1, 20, 20, "DRY: THIN", "o")], [("@1", "pop"), ("@2", "pop")]),
 S("bg_field", [[(0, 20, G, "ers_t")]], [("prop", 0, 1, "rings", 120, 60, 6), ("text", "@1", 1, 90, 14, "1000s YEARS", "f")], [("@1", "ting")]),
 S("bg_endtime", [[(0, 80, G, "lkg_sit")]], [("prop", 0, 1, "tree", 96, 96, 1.0), ("text", "@1", 1, 20, 14, "LIKE LOKI", "g")], [("@1", "ting")]),
 # ---- 16장면 다음 편 예고
 S("bg_title", [[(0, 70, G, "lok_s"), (0.4, 70, G, "lok_u")]], [("text", "@1", 1, 20, 14, "10 RINGS", "f"), ("prop", "@1", 1, "rope", 150, 60)], [(0.4, "ting")]),
 S("bg_title", [[(0, 20, G, "lok_u")]], [("text", 0, 1, 80, 14, "SHANG-CHI", "r"), ("tw", "@1", 96, 30)], [(0.05, "ting"), ("@1", "pop")]),
]

EP = E.Episode(rec="marvel-07", voice="marvel07_voice_soft.wav", out="marvel07_full.mp4", layout="long",
               specs=SPECS, label="마블 예습 7편 · 로키", group=9)
EP.sway, EP.logo, EP.rev = False, True, "7.1"
if len(EP.specs) == len(EP.cuts): resolve(EP)
if __name__ == "__main__":
    E.main(EP)
