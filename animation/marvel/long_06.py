"""마블 예습 6편 "어벤져스: 엔드게임" 긴 영상 (1920x1080, 672.07초, 92컷). 5편과 같은 규칙·엔진.
고정 카메라(줌·팬·흔들림·플래시 없음), 인물 흔들림 없음, 오른쪽 위 로고, 변하는 장면은 정지 단계로.
슬픈 장면(블랙 위도우, 토니)은 조용하게: 떨어지는 모습·다친 모습 없이 빛나는 돌, 꽃, 눈물로만.
음성: Release story-marvel-06 녹음 그대로(새 녹음 없음). 영상에는 짧게 튀는 두 곳(2:37.8, 2:58.3)만
      부드럽게 낮춘 사본 marvel06_voice_soft.wav 를 쓴다.
시간: 컷 안 비율(0~1), "@n"(이 컷 n번째 문장 시작), "@n+0.3"(그 문장의 30% 지점).
    python3 animation/marvel/long_06.py --list | --measure | --preview | --frames 12 300 | (없음: 최종 렌더)
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cutengine as E
from cutengine import L3
import long_04, long_05
from long_05 import S, alt, resolve, G, HY

C = L3.C
def P_van(cv, d, x, y, u, T, shake=0):
    d.rectangle((x, y, x + 50, y + 26), fill=C("O"), outline=C("k")); d.rectangle((x + 34, y + 4, x + 48, y + 12), fill=C("c")); d.rectangle((x + 4, y + 10, x + 30, y + 13), fill=C("o"))
    for wx in (10, 40): d.ellipse((x + wx - 5, y + 22, x + wx + 5, y + 32), fill=C("k"))
    if shake and int(T * 6) % 2: d.text((x + 12, y - 10), "!", fill=C("r"))
def P_tunnel(cv, d, x, y, u, T):
    for j in range(5): r = 4 + ((T * 14 + j * 8) % 40); d.ellipse((x - r, y - r * 0.6, x + r, y + r * 0.6), outline=C("cnVvC"[j]))
def P_flowers(cv, d, x, y, u, T, n=5):
    for j in range(n):
        cx, cy = x + j * 14 + (int(T * 2 + j) % 3), y + (j % 2) * 4
        for q in range(5): a = q * 2 * math.pi / 5; d.ellipse((cx + math.cos(a) * 3 - 2, cy + math.sin(a) * 3 - 2, cx + math.cos(a) * 3 + 2, cy + math.sin(a) * 3 + 2), fill=C("wpf"[j % 3]))
        d.point((cx, cy), fill=C("y"))
def P_phone(cv, d, x, y, u, T):
    d.rectangle((x, y, x + 10, y + 16), fill=C("d"), outline=C("k")); d.rectangle((x + 2, y + 2, x + 8, y + 12), fill=C("c"))
    if int(T * 4) % 2: d.arc((x + 8, y - 4, x + 20, y + 8), -60, 40, fill=C("f")); d.arc((x + 10, y - 8, x + 26, y + 12), -60, 40, fill=C("f"))
def P_birds(cv, d, x, y, u, T):
    for j in range(6):
        bx = x + j * 14 + u * 40; by = y - j * 5 - u * 30; w = 3 if int(T * 6 + j) % 2 else 1
        d.line((bx - 4, by - w, bx, by), fill=C("k")); d.line((bx, by, bx + 4, by - w), fill=C("k"))
def P_portals(cv, d, x, y, u, T, n=1):
    for j in range(n):
        cx = x + (j % 5) * 34; cy = y + (j // 5) * 26; r = 10
        d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=C("o")); d.ellipse((cx - r + 2, cy - r + 2, cx + r - 2, cy + r - 2), outline=C("O"))
        for q in range(6): a = T * 3 + q; d.point((round(cx + math.cos(a) * r), round(cy + math.sin(a) * r)), fill=C("f"))
def P_ant(cv, d, x, y, u, T, load=1):
    d.ellipse((x, y, x + 4, y + 3), fill=C("k")); d.ellipse((x + 4, y, x + 8, y + 3), fill=C("k")); d.ellipse((x + 8, y - 1, x + 12, y + 3), fill=C("k"))
    for q in range(3): d.line((x + 3 + q * 3, y + 3, x + 1 + q * 3 + (int(T * 8 + q) % 2), y + 6), fill=C("k"))
    if load: d.rectangle((x - 2, y - 10, x + 14, y - 2), fill=C("r"), outline=C("k"))
def P_elephant(cv, d, x, y, u, T):
    d.ellipse((x, y, x + 50, y + 30), fill=C("e")); d.ellipse((x + 40, y - 6, x + 62, y + 16), fill=C("e")); d.rectangle((x + 56, y + 8, x + 60, y + 30), fill=C("e"))
    for lx in (6, 18, 30, 40): d.rectangle((x + lx, y + 24, x + lx + 7, y + 40), fill=C("e"))
    d.point((x + 52, y + 2), fill=C("k")); d.ellipse((x + 38, y - 2, x + 48, y + 14), fill=C("W"))
def P_block(cv, d, x, y, u, T): d.rectangle((x, y, x + 14, y + 10), fill=C("r"), outline=C("k")); d.ellipse((x + 2, y - 3, x + 6, y + 1), fill=C("r")); d.ellipse((x + 8, y - 3, x + 12, y + 1), fill=C("r"))
def P_crack(cv, d, x, y, u, T): d.line((x, y, x + 4, y + 8, x - 2, y + 16, x + 3, y + 24), fill=C("k"), width=2)
def P_split_shield(cv, d, x, y, u, T):
    d.pieslice((x - 12, y - 12, x + 12, y + 12), 90, 270, fill=C("r")); d.pieslice((x - 8, y - 8, x + 8, y + 8), 90, 270, fill=C("w")); d.pieslice((x - 5, y - 5, x + 5, y + 5), 90, 270, fill=C("b"))
def P_calc(cv, d, x, y, u, T):
    d.rectangle((x, y, x + 46, y + 30), fill=C("B"), outline=C("k"))
    for j in range(4): d.line((x + 4, y + 6 + j * 6, x + 4 + (int(T * 12) + j * 9) % 38, y + 6 + j * 6), fill=C("c"))
    d.ellipse((x + 30, y + 14, x + 42, y + 26), outline=C("f"))
def P_gem(cv, d, x, y, u, T, idx=5):
    col = "bygrvo"[idx]; d.polygon([(x, y - 7), (x + 6, y), (x, y + 7), (x - 6, y)], fill=C(col), outline=C("k")); d.point((x - 2, y - 3), fill=C("C"))
    r = 10 + int(T * 4) % 2; d.ellipse((x - r, y - r, x + r, y + r), outline=C(col))
for _n, _f in list(globals().items()):
    if _n.startswith("P_"): L3.PROPS[_n[2:]] = _f
L3.AMB.update({"bg_farm": "day", "bg_compound": "day", "bg_ruins": "dust", "bg_cabin": "day", "bg_hall": "dust", "bg_quantum": "stars", "bg_bench": "day", "bg_camp": "day"})

SPECS = [
 # ---- 1장면 인트로
 S("bg_title", [[(0, -50, G, "walk:irn"), (0.35, 14, G, "walk:irn"), (0.4, 14, G, "irn_u")], [(0.15, 230, G, "walk:cap!"), (0.5, 74, G, "walk:cap!"), (0.55, 74, G, "cap_hero!")], [("@1", 132, G, "thr_u!")]],
   [("tw", 0.42, 30, 36), ("tw", 0.57, 90, 36), ("text", "@1", 1, 72, 14, "ENDGAME", "f")], [(0.4, "pop"), (0.55, "pop"), ("@1", "ting")]),
 S("bg_wakfield", [[(0, 110, HY, "thn6_s!"), ("@1", 110, HY, "thn6_u!"), ("@1+0.6", 110, HY, "thn6_snap!")]], [("bubble", 0, "@1", 20, 20, "REMEMBER?"), ("prop", "@1+0.6", 1, "waves", 140, 30)], [("@1+0.6", "pop")]),
 S("bg_wakfield", [[(0, 20, G, "spd_s"), (0.3, 20, G, "dust1:spd_s"), (0.65, 20, G, "dust2:spd_s")], [(0, 100, G, "grt_s!"), (0.3, 100, G, "dust1:grt_s!"), (0.65, 100, G, "dust3:grt_s!")]], [], [(0.3, "ting")]),
 S("bg_title", [[(0, 10, G, "cap_s")] + alt(10, G, ["cap_s", "cap_u"], "@1", 1, 4), [(0, 60, G, "wid_s")] + alt(60, G, ["wid_s", "wid_u"], "@2", 1, 3), [(0, 110, HY, "hlk_s"), ("@3", 110, HY, "hlk_u")]],
   [("text", "@1", 1, 50, 14, "LAST MISSION", "f"), ("tw", "@3", 60, 30)], [("@1", "ting"), ("@3", "pop")]),
 # ---- 2장면 우주의 토니
 S("bg_space", [[(0, 70, 40, "fly:irn_s")]], [("prop", 0, 1, "planet", 160, 30, "u"), ("text", "@1", 1, 20, 14, "TITAN", "R")], [(0.1, "pop")]),
 S("bg_space", [[(0, 70, G, "ton_s")] + alt(70, G, ["ton_s", "ton_t"], 0.2, 1, 4)], [("prop", 0, 1, "planet", 30, 30, "u")], []),
 S("bg_space", [[(0, 70, G, "ton_s")]], [("prop", 0, 0.5, "food", 20, 60, 1), ("text", 0.5, 1, 20, 14, "LOW AIR", "r"), ("prop", 0.6, 1, "zz", 120, 40)], [(0.5, "pop")]),
 S("bg_space", [[(0, 70, G, "ton_s"), ("@0+0.5", 70, G, "ton_u")]], [("glow", "@0+0.3", 1, 150, 30, 4, 18, "f"), ("text", "@1", 1, 110, 70, "?", "f")], [("@0+0.3", "power")]),
 S("bg_space", [[(0, 130, 30, "fly:cmv_fly"), ("@1", 100, 20, "cmv_fly")], [("@2", -40, 40, "fly:irn_s"), (1, 60, 40, "fly:irn_s")]], [("text", 0, "@1", 20, 14, "CAPTAIN MARVEL", "r"), ("prop", "@2", 1, "planet", 150, 70, "b")], [(0.05, "ting"), ("@2", "power")]),
 # ---- 3장면 타노스의 밭
 S("bg_farm", [[(0, -50, G, "walk:cap"), (0.4, 10, G, "walk:cap"), (0.45, 10, G, "cap_s")], [("@1", 110, HY, "thn0_s!")]], [("text", "@1", 1, 60, 14, "FARM", "g")], [("@1", "pop")]),
 S("bg_farm", [[(0, 10, G, "cap_u")], [(0, 110, HY, "thn0_s!")]], [("bubble", "@1", 1, 60, 20, "EMPTY!"), ("prop", "@1", 1, "gauntlet", 64, 50, 0)], [("@1", "bonk")]),
 S("bg_farm", [[(0, 110, HY, "thn0_t!")]], [("prop", 0, 0.5, "stones", 20, 40, 6), ("prop", 0.5, 1, "puff", 50, 40), ("text", 0.5, 1, 20, 60, "GONE", "W")], [(0.5, "boing")]),
 S("bg_farm", [[(0, 10, G, "thx_s"), ("@1", 10, G, "thx_swing"), ("@2", 10, G, "thx_s")], [(0, 110, HY, "thn0_s!"), ("@1+0.3", 120, 60, "tum:thn0_s"), ("@1+0.6", 120, HY, "thn0_s!")]],
   [("pow", "@1+0.3", 100, 60, "W"), ("stars", "@1+0.6", 1, 150, 26), ("text", "@2", 1, 20, 14, "...", "W") if False else ("prop", "@2", 1, "tear", 40, 30)], [("@1+0.3", "bonk")]),
 # ---- 4장면 오 년 뒤
 S("bg_hall", [[(0, 80, G, "cap_s"), ("@2", 80, G, "cap_t")]], [("text", 0, "@1", 70, 14, "5 YEARS LATER", "f"), ("prop", "@2", 1, "heart2", 120, 30)], [(0.05, "ting")]),
 S("bg_compound", [[(0, 70, G, "wid_s")] + alt(70, G, ["wid_s", "wid_t"], 0.2, 1, 4)], [("prop", 0.3, 1, "tablet", 120, 50)], [(0.3, "pop")]),
 S("bg_cabin", [[(0, 10, G, "thf_s"), ("@0+0.5", 10, G, "thf_t")], [(0.55, 110, HY, "phk_s!")]], [("text", 0, 0.5, 60, 14, "THOR", "f"), ("text", 0.55, 1, 100, 14, "HULK", "g")], [(0.55, "pop")]),
 S("bg_cabin", [[(0, 70, HY, "phk_s"), (0.5, 70, HY, "phk_t")]], [("bubble", 0.5, 1, 20, 20, "HI!")], [(0.5, "pop")]),
 S("bg_cabin", [[(0, 10, G, "ton_s"), (0.5, 10, G, "ton_t")], [(0, 70, G, "pep_s!")], [(0.2, 130, G, "mgn_s!"), (0.6, 130, G, "mgn_u!")]], [("prop", 0.6, 1, "heart2", 150, 20)], [(0.6, "pop")]),
 # ---- 5장면 앤트맨
 S("bg_compound", [], [("prop", 0, 0.25, "van", 70, 66, 0), ("prop", 0.25, 0.5, "van", 72, 64, 1), ("prop", 0.5, 0.75, "van", 70, 66, 1), ("prop", 0.75, 1, "van", 72, 64, 1),
   ("pow", 0.25, 90, 60, "W"), ("pow", 0.5, 100, 64, "f"), ("text", "@1", 1, 20, 14, "BOOM!", "f")], [(0.25, "bonk"), (0.5, "bonk"), ("@1", "pop")]),
 S("bg_compound", [[(0, 100, G, "ant_s!"), ("@1", 100, G, "scot_u!")]], [("prop", 0, 1, "van", 20, 66, 0), ("text", "@1", 1, 60, 14, "ANT-MAN", "r")], [("@1", "pop")]),
 S("bg_quantum", [[(0, 70, G, "ant_s")]], [("prop", 0, 1, "tunnel", 96, 54)], [(0.1, "power")]),
 S("bg_quantum", [[(0, 70, G, "ant_s"), ("@1", 70, G, "scot_t~")]], [("prop", 0, "@1", "clock", 150, 40), ("text", 0.2, "@1", 120, 70, "5 YRS = 5 HRS", "c"), ("prop", 0, 1, "tunnel", 96, 54)], [(0.2, "ting")]),
 S("bg_compound", [[(0, 20, G, "scot_t~"), (0.5, 20, G, "scot_u~")], [(0, 120, G, "cap_s!")]], [("prop", 0.3, 1, "tunnel", 70, 40)], [(0.3, "power")]),
 S("bg_compound", [[(0, 20, G, "scot_u~"), ("@1", 20, G, "scot_s")], [(0, 120, G, "cap_s!"), ("@1", 120, G, "cap_u!")]], [("prop", 0, "@1", "stones", 60, 20, 6), ("tw", "@1", 132, 30)], [("@1", "ting")]),
 S("bg_compound", [[(0, 20, G, "cap_t")] + alt(20, G, ["cap_t~", "cap_u~"], "@1", 1, 4)], [("prop", 0, "@1", "stones", 90, 30, 6), ("prop", "@1", "@2", "stones", 90, 30, 6, 5), ("text", "@2", 1, 70, 14, "TIME HEIST", "f")],
   [("@1", "pop"), ("@2", "ting")]),
 # ---- 6장면 토니의 결심
 S("bg_compound", [[(0, 70, G, "ton_s")]], [("text", 0.1, 1, 60, 14, "GENIUS ONLY", "c"), ("prop", 0.3, 1, "calc", 120, 46)], [(0.3, "pop")]),
 S("bg_cabin", [[(0, 20, G, "ton_s!"), ("@1", 20, G, "ton_t")], [("@1", 120, G, "mgn_s!")]], [("bubble", 0.1, "@1", 60, 20, "NO"), ("prop", "@1", 1, "heart2", 150, 22)], [(0.1, "pop")]),
 S("bg_night", [[(0, 30, G, "ton_s"), ("@1", 30, G, "ton_u")]], [("prop", 0, 1, "calc", 100, 46), ("text", "@1", 1, 110, 30, "EUREKA!", "f")], [("@1", "ting")]),
 S("bg_cabin", [[(0, 30, G, "ton_s")] + alt(30, G, ["ton_s", "ton_t"], "@1", 1, 4)], [("prop", 0, 1, "zz", 130, 50), ("prop", "@2", 1, "heart2", 70, 24)], [("@2", "pop")]),
 S("bg_compound", [[(0, 200, G, "walk:ton!"), (0.35, 100, G, "walk:ton!"), (0.4, 100, G, "ton_t!")], [(0, 20, G, "cap_s")], [("@1", 74, 70, "proj")]] if False else
   [[(0, 200, G, "walk:ton!"), (0.35, 110, G, "walk:ton!"), (0.4, 110, G, "ton_t!")], [(0, 20, G, "cap_s"), ("@1", 20, G, "cap_u")]], [("proj", "@1", "@1+0.6", 110, 70, 64, 66, "shield_s", 6)], [("@1+0.6", "clang")]),
 S("bg_compound", [[(0, 110, G, "ton_t!~"), ("@1", 110, G, "ton_u!~")], [(0, 20, G, "cap_s"), ("@1", 20, G, "cap_stand")]], [("bubble", "@1", 1, 60, 20, "TOGETHER")], [("@1", "ting")]),
 # ---- 7장면 시간 여행 1팀
 S("bg_compound", [[(0, 0, G, "cap_s")], [(0, 46, G, "irn_s")], [(0, 92, G, "ant_s")], [(0, 138, G, "thr_s!")]], [("prop", 0.3, 1, "tunnel", 96, 30), ("text", 0.1, 1, 60, 14, "3 TEAMS", "f")], [(0.3, "power")]),
 S("bg_nyc", [[(0, 20, G, "cap_s"), ("@1", 20, G, "cap_t")], [("@1+0.3", 130, G, "cap_stand!")]], [("text", 0, "@1", 70, 14, "NEW YORK 2012", "f"), ("bubble", "@1+0.4", 1, 70, 22, "!?")], [("@1+0.3", "pop")]),
 S("bg_nyc", [[(0, 20, G, "cap_block"), (0.3, 30, G, "cap_wind"), (0.6, 20, G, "cap_block")], [(0, 120, G, "cap_block!"), (0.3, 110, G, "cap_wind!"), (0.6, 120, G, "cap_block!")]],
   [("pow", 0.3, 96, 70, "W"), ("pow", 0.6, 96, 64, "f"), ("text", 0.8, 1, 70, 14, "HA HA", "f")], [(0.3, "clang"), (0.6, "clang")]),
 S("bg_nyc", [[(0, 20, G, "irn_s"), ("@1", 20, G, "irn_t")], [(0, 70, G, "ant_s")]], [("proj", 0, "@0+0.6", 110, 60, 200, 30, "cube", 20), ("bubble", "@0+0.6", "@1", 120, 20, "OOPS")], [(0.1, "boing")]),
 S("bg_camp", [[(0, 20, G, "ton_s"), ("@1", 20, G, "ton_t")], [("@1", 120, G, "how_s!")]], [("text", 0, "@1", 60, 14, "1970", "f")], [(0.05, "power"), ("@1", "pop")]),
 S("bg_camp", [[(0, 20, G, "ton_s")] + alt(20, G, ["ton_s", "ton_t"], "@1", 1, 3), [(0, 120, G, "how_t!~"), ("@1", 120, G, "how_s!")]], [("prop", "@1", 1, "heart2", 70, 24)], [("@1", "pop")]),
 # ---- 8장면 시간 여행 2팀
 S("bg_asgard", [[(0, 20, G, "thf_s")], [(0, 90, G, "rkt_s")]], [("text", 0, "@1", 70, 14, "TEAM 2", "f"), ("text", "@1", 1, 60, 14, "ASGARD", "f")], [("@1", "power")]),
 S("bg_asgard", [[(0, 20, G, "thf_s"), ("@1", 20, G, "thf_t")], [(0.2, 120, G, "frg_s!"), ("@1", 120, G, "frg_t!")]], [("prop", "@1", 1, "heart2", 96, 24)], [(0.2, "ting")]),
 S("bg_asgard", [[(0, 40, G, "thf_s"), ("@1", 40, G, "thf_u")], [(0, 100, G, "frg_t!~"), ("@1", 100, G, "frg_s!")]], [("prop", 0, "@1", "heart2", 90, 24)], [("@1", "pop")]),
 S("bg_asgard", [[(0, 40, G, "thf_u"), ("@1", 40, G, "thf_s")]], [("proj", 0, 0.4, 190, 30, 70, 60, "cube", 0) if False else ("prop", 0, 0.45, "hammer", 150, 40, 1), ("prop", 0.45, 1, "hammer", 80, 60), ("text", "@1", 1, 100, 14, "MJOLNIR!", "f")],
   [(0.45, "clang"), ("@1", "ting")]),
 # ---- 9장면 시간 여행 3팀 (조용하게)
 S("bg_vormir", [[(0, 20, G, "wid_s")], [(0, 70, G, "hwk_s")]], [("text", 0, "@1", 70, 14, "TEAM 3", "f"), ("prop", "@1", 1, "gem", 150, 30, 5)], [("@1", "ting")]),
 S("bg_vormir", [[(0, 20, G, "wid_s")], [(0, 70, G, "hwk_s")]], [("prop", 0, 1, "gem", 150, 30, 5), ("prop", "@1", 1, "heart2", 120, 50)], []),
 S("bg_vormir", [[(0, 20, G, "wid_t~"), ("@1", 20, G, "wid_s")], [(0, 90, G, "hwk_t!~"), ("@1", 90, G, "hwk_s!")]], [("bubble", 0.1, "@1", 30, 16, "ME!"), ("bubble", 0.3, "@1", 110, 16, "NO, ME!"), ("prop", "@1", 1, "heart2", 70, 24)], [(0.1, "pop")]),
 S("bg_vormir", [[(0, 20, G, "wid_s"), ("@1", 20, G, "dust1:wid_s"), ("@1+0.5", 20, G, "dust3:wid_s")], [(0, 90, G, "hwk_s!")]], [("glow", 0, 1, 150, 30, 4, 12, "o"), ("prop", "@1", 1, "heart2", 40, 26)], [("@1", "ting")]),
 S("bg_vormir", [[(0, 70, G, "hwk_s")]], [("prop", 0, 1, "gem", 120, 60, 5), ("prop", "@1", 1, "tear", 96, 52), ("prop", "@1", 1, "flowers", 20, 90, 3)], [(0.1, "ting")]),
 # ---- 10장면 헐크의 딱
 S("bg_compound", [[(0, 10, G, "irn_s"), ("@1", 10, G, "irn_end_t")]], [("prop", 0, "@1", "stones", 90, 30, 6), ("text", 0.1, "@1", 60, 60, "6 STONES!", "f")], [(0.05, "ting"), ("@1", "power")]),
 S("bg_compound", [[(0, 10, G, "irn_end_s")], [("@1", 100, HY, "phk_glove!")]], [("text", 0, "@1", 60, 14, "TOO STRONG", "r")], [("@1", "clang")]),
 S("bg_compound", [[(0, 70, HY, "phk_glove")] + alt(70, HY, ["phk_glove", "phk_s"], 0, "@1", 3) + [("@1", 70, HY, "phk_snap")]], [("glow", 0, 1, 80, 70, 4, 14, "f"), ("prop", "@1+0.5", 1, "waves", 70, 30)], [("@1+0.5", "pop")]),
 S("bg_compound", [[(0, 70, HY, "phk_snap"), ("@1", 70, HY, "phk_s")]], [("prop", 0, "@1", "birds", 20, 40), ("prop", "@1", 1, "phone", 150, 60), ("prop", "@2", 1, "people", 10, 72, 0)], [(0.05, "pop"), ("@1", "ting"), ("@2", "ting")]),
 # ---- 11장면 과거의 타노스
 S("bg_ruins", [], [("pow", "@0+0.5", 96, 60, "W"), ("prop", "@0+0.5", 1, "puff", 96, 50), ("prop", "@1", 1, "crack", 60, 60)], [("@0+0.5", "bonk"), ("@1", "boing")]),
 S("bg_ruins", [[(0, 200, HY, "walk:thn0!"), (0.45, 110, HY, "walk:thn0!"), (0.5, 110, HY, "thn0_t!")]], [("prop", 0, 0.5, "tunnel", 140, 40)], [(0.5, "power")]),
 S("bg_ruins", [[(0, 110, HY, "thn0_t!")]], [("prop", 0.2, 1, "planet", 40, 40, "b"), ("text", 0.5, 1, 20, 70, "RESET?", "r")], [(0.5, "pop")]),
 S("bg_ruins", [[(0, 110, HY, "thn0_t!~"), ("@1", 110, HY, "thn0_s!")], [("@1", 0, G, "cap_s")], [("@1+0.3", 46, G, "irn_s")]], [], [("@1", "pop")]),
 S("bg_ruins", [[(0, 0, G, "cap_stand")], [(0, 46, G, "irn_s")], [(0, 92, G, "thx_s") if False else (0, 110, HY, "thn0_s!")]], [("text", "@1", 1, 20, 14, "TOO STRONG", "r")], [("@1", "bonk")]),
 S("bg_ruins", [[(0, 10, G, "cap_block"), (0.3, 10, G, "cap_s")], [(0, 110, HY, "thn0_fwd!")], [("@1", 46, 60, "lie:thr_s")]], [("prop", 0.3, 1, "split_shield", 40, 60), ("pow", 0.25, 60, 60, "W"), ("prop", "@1", 1, "hammer", 30, 86)], [(0.25, "clang"), ("@1", "bonk")]),
 S("bg_ruins", [[(0, 10, G, "cap_s"), ("@1", 10, G, "cap_ham")], [(0, 110, HY, "thn0_s!")]], [("prop", 0, 0.5, "hammer", 60, 86), ("proj", 0.5, "@1", 60, 86, 40, 50, "shield_s", 0) if False else ("prop", 0.5, "@1", "hammer", 50, 60, 1), ("bubble", 0.2, "@1", 60, 20, "WHO?")],
   [(0.5, "boing"), ("@1", "clang")]),
 S("bg_ruins", [[(0, 10, G, "cap_ham")], [(0, 60, 60, "lie:thr_s"), ("@2", 70, G, "thr_u")]], [("text", "@1", 1, 20, 14, "WORTHY!", "f")], [("@1", "ting"), ("@2", "pop")]),
 S("bg_ruins", [[(0, 70, G, "thr_t~"), ("@1", 0, G, "cap_ham_t")], [("@1", 110, HY, "thn0_s!"), ("@1+0.5", 120, 60, "tum:thn0_s"), ("@1+0.7", 120, HY, "thn0_s!")]],
   [("bubble", 0.1, "@1", 100, 20, "I KNEW IT!"), ("prop", "@1+0.2", "@1+0.6", "bolt", 130, 70, 0), ("stars", "@1+0.7", 1, 150, 26)], [("@1+0.2", "power"), ("@1+0.5", "bonk")]),
 # ---- 12장면 모두 돌아오다
 S("bg_ruins", [[(0, 30, G, "out_s"), (0.3, 30, G, "out_w1")], [(0, 80, G, "out_s")], [(0, 130, G, "out_w1")]], [("prop", 0, 1, "tunnel", 96, 20)], [(0.1, "power")]),
 S("bg_ruins", [[(0, 10, G, "cap_s"), ("@1", 10, G, "cap_stand")]], [("prop", 0, 1, "split_shield", 70, 60), ("bubble", "@1", 1, 60, 20, "ON YOUR LEFT"), ("tw", "@2", 140, 50)], [("@1", "ting")]),
 S("bg_ruins", [[(0, 10, G, "cap_stand")]], [("prop", 0, "@1", "portals", 60, 30, 2), ("prop", "@1", 1, "portals", 28, 20, 10)], [(0.05, "pop"), ("@1", "power")]),
 S("bg_ruins", [[(0.05, 10, G, "pan_u")], [(0.2, 56, G, "wak_s")], [("@1", 100, G, "spd_u")], [("@1+0.5", 146, G, "dst_magic!")]], [("prop", 0, 1, "portals", 28, 14, 5)], [(0.05, "pop"), ("@1", "pop"), ("@1+0.5", "pop")]),
 S("bg_ruins", [[(0, 0, G, "stl_s")], [(0, 46, G, "grt_s")], [(0.3, 140, 6, "fly:cmv_fly")], [("@1", 98, G, "cap_ham")]], [("prop", 0, "@1", "portals", 28, 14, 5), ("text", "@2", 1, 30, 14, "AVENGERS!", "f")], [(0.3, "ting"), ("@2", "power")]),
 # ---- 13장면 장갑 이어달리기
 S("bg_ruins", [[(0, 10, G, "spd_s"), (0.5, 10, G, "spd_u")], [(0, 120, G, "pan_s!"), (0.5, 120, G, "pan_u!")]], [("proj", 0, 0.5, 140, 60, 40, 60, "cube", 20) if False else ("prop", 0.0, 0.5, "gauntlet", 120, 40, 6), ("prop", 0.5, 1, "gauntlet", 30, 40, 6)], [(0.5, "pop")]),
 S("bg_ruins", [[(0, 110, HY, "thn0_s!"), ("@1", 110, HY, "thn6_s!"), ("@2", 110, HY, "thn6_u!"), ("@2+0.5", 110, HY, "thn6_snap!")], [(0, 10, G, "irn_s")]], [("text", "@2+0.5", 1, 20, 14, "SNAP?", "f")], [("@1", "clang"), ("@2+0.5", "pop")]),
 # ---- 14장면 토니의 딱
 S("bg_ruins", [[(0, 110, HY, "thn0_snap!"), ("@1", 110, HY, "thn0_s!")], [(0, 10, G, "irn_s")]], [("bubble", "@1", 1, 100, 20, "?!"), ("bubble", "@2", 1, 30, 20, "WHERE?")], [(0.05, "boing")]),
 S("bg_ruins", [[(0, 30, G, "irn_end_s"), ("@0+0.4", 30, G, "irn_end_t")]], [("prop", "@0+0.4", 1, "stones", 100, 40, 6), ("glow", "@0+0.4", 1, 60, 70, 4, 10, "f")], [("@0+0.4", "ting")]),
 S("bg_ruins", [[(0, 30, G, "irn_end_t")]], [("prop", 0, 1, "gauntlet", 100, 40, 6) if False else ("prop", 0, 1, "stones", 100, 40, 6), ("text", "@1", 1, 90, 70, "1 FUTURE", "g"), ("prop", "@1", 1, "one", 150, 30)], [("@1", "ting")]),
 S("bg_ruins", [[(0, 30, G, "irn_end_s"), ("@1", 30, G, "irn_end_t")], [(0, 110, HY, "thn0_s!")]], [("text", 0, "@1", 70, 14, "THE ONE", "g")], [("@1", "pop")]),
 S("bg_ruins", [[(0, 20, G, "irn_end_t~"), ("@1", 20, G, "irn_end_u")], [(0, 110, HY, "thn0_s!")]], [("prop", "@1+0.4", 1, "waves", 50, 30), ("text", "@1+0.4", 1, 70, 14, "SNAP", "f")], [("@1+0.4", "pop")]),
 S("bg_ruins", [[(0, 20, G, "irn_end_u")], [(0, 110, HY, "thn0_s!"), (0.25, 110, HY, "dust1:thn0_s!"), (0.55, 110, HY, "dust2:thn0_s!"), (0.8, 110, HY, "dust3:thn0_s!")]], [], [(0.25, "ting"), (0.55, "ting")]),
 # ---- 15장면 아이언맨의 마지막 (조용하게)
 S("bg_ruins", [[(0, 40, G, "irn_end_s")]], [("glow", 0, 1, 70, 66, 4, 12, "f"), ("text", 0.3, 1, 100, 30, "TOO MUCH", "W")], [(0.1, "power")]),
 S("bg_ruins", [[(0, 20, G, "ton_rest")], [("@0+0.4", 80, G, "spd_s!")], [("@1", 130, G, "pep_s!")]], [], [("@1", "pop")]),
 S("bg_ruins", [[(0, 20, G, "ton_rest")], [(0, 80, G, "spd_s!")], [(0, 130, G, "pep_t!")]], [("prop", 0.4, 1, "heart2", 40, 26)], []),
 S("bg_cabin", [], [("prop", 0, 1, "flowers", 40, 70, 5), ("prop", "@1", 1, "flowers", 110, 66, 4), ("text", 0.1, "@1", 60, 14, "THANK YOU", "f"), ("prop", "@1", 1, "heart2", 96, 30)], [(0.1, "ting")]),
 # ---- 16장면 할아버지 캡틴
 S("bg_compound", [[(0, 70, G, "cap_s"), ("@1", 70, G, "cap_u")]], [("prop", "@1", 1, "tunnel", 96, 30), ("prop", "@1", 1, "stones", 100, 70, 6)], [("@1", "power")]),
 S("bg_compound", [[(0, 20, G, "sam_s"), ("@1", 20, G, "sam_t")], [(0, 110, HY, "phk_s!")]], [("prop", 0, 1, "clock", 96, 30), ("bubble", "@1", 1, 60, 20, "WHERE?")], [("@1", "pop")]),
 S("bg_bench", [[(0, 100, G, "old_s"), ("@1", 100, G, "old_t")]], [("text", "@1", 1, 20, 14, "CAPTAIN!", "f")], [("@1", "ting")]),
 S("bg_bench", [[(0, 30, G, "cap_s"), (0.5, 30, G, "cap_t")], [(0, 100, G, "peggy_stand!"), (0.5, 100, G, "peg_t!")]], [("prop", 0.4, 1, "heart2", 86, 24), ("text", 0, 1, 20, 14, "1940s", "f")], [(0.4, "pop")]),
 S("bg_bench", [[(0, 30, G, "cap_t")], [(0, 100, G, "peg_t!")]], [("prop", 0, 1, "heart2", 86, 24), ("text", "@1", 1, 60, 14, "THE DANCE", "f"), ("tw", "@1", 80, 20)], [("@1", "ting")]),
 S("bg_bench", [alt(20, G, ["sam_s", "sam_t"], 0, 1, 5), alt(100, G, ["old_shield!", "old_t!~"], 0, 1, 4)], [("tw", 0.5, 70, 40)], [("@1", "pop")]),
 S("bg_bench", [alt(20, G, ["sam_shield", "sam_s"], 0, 1, 5), [(0, 100, G, "old_t!~"), ("@1", 100, G, "old_s!")]], [("text", "@1", 1, 30, 14, "STORY 13", "c"), ("tw", 0.2, 40, 30)], [(0.2, "ting")]),
 # ---- 17장면 과학 한 스푼: 개미의 힘
 S("bg_science", [[(0, 30, G, "ant_s"), ("@1", 30, G, "ant_u")]], [("text", 0, 1, 64, 13, "SCIENCE", "f"), ("prop", "@1", 1, "ant", 120, 80, 0), ("bubble", "@2", 1, 110, 40, "STRONG?")], [(0.05, "ting"), ("@2", "pop")]),
 S("bg_field", [], [("prop", 0, 1, "ant", 80, 86, 1), ("text", 0.1, "@1", 30, 20, "x10", "f"), ("text", "@1", 1, 30, 20, "x50!", "f"), ("text", "@2", 1, 100, 40, "SMALL", "c")], [("@1", "pop"), ("@2", "ting")]),
 S("bg_field", [], [("prop", 0, 1, "ant", 80, 86, 1), ("text", 0, 1, 30, 20, "LIGHT BODY", "c"), ("text", "@1", 1, 30, 40, "STRONG MUSCLE", "f")], [("@1", "pop")]),
 S("bg_field", [[("@1", 20, G, "irn_s~")]], [("prop", 0, "@1", "ant", 80, 86, 1), ("text", 0, "@1", 40, 30, "SMALL = STRONG", "f")], [("@1", "pop")]),
 S("bg_science", [[(0, 20, G, "irn_t~"), (0.5, 20, G, "irn_u~")]], [("prop", 0, 1, "ant", 110, 86, 0), ("prop", 0.3, 1, "block", 130, 80)], [(0.3, "pop")]),
 S("bg_field", [], [("prop", 0, 1, "elephant", 50, 50), ("text", "@1", 1, 20, 20, "HEAVY!", "r")], [("@1", "bonk")]),
 S("bg_field", [[(0, 20, G, "ant_u")]], [("prop", 0, 1, "ant", 120, 86, 1), ("prop", "@1", 1, "heart2", 70, 30)], [("@1", "ting")]),
 # ---- 18장면 다음 편 예고
 S("bg_nyc", [[(0, 70, G, "lok_s"), (0.4, 70, G, "lok_u")]], [("proj", 0, 1, 104, 60, 104, 60, "cube", 0), ("text", 0.5, 1, 20, 14, "NEXT", "f")], [(0.4, "power")]),
 S("bg_title", [[(0, 70, G, "lok_t"), ("@1", 70, G, "lok_u")]], [("text", "@1", 1, 80, 14, "LOKI", "g"), ("tw", "@1", 96, 30)], [("@1", "ting")]),
]

EP = E.Episode(rec="marvel-06", voice="marvel06_voice_soft.wav", out="marvel06_full.mp4", layout="long",
               specs=SPECS, label="마블 예습 6편 · 어벤져스: 엔드게임", group=9)
EP.sway, EP.logo, EP.rev = False, True, "6.0"
if len(EP.specs) == len(EP.cuts): resolve(EP)
if __name__ == "__main__":
    E.main(EP)
