"""마블 예습 9편 "스파이더맨: 노 웨이 홈" 긴 영상 (1920x1080 렌더 → 업로드용 720p, 666.7초, 93컷). 5·6편과 같은 규칙·엔진.
고정 카메라(줌·팬·흔들림·플래시 없음), 인물 흔들림 없음, 오른쪽 위 '엉뚱한 동화극장' 로고 고정, 변하는 장면은 정지 단계로.
말하는 사람만 입을 움직인다: 피터(owner)=ptc_t/ptr_t, 문어 박사(아빠)=ock_t/ock_calm_t, 그린 고블린(devil)=gob_t/gob_laugh~, 과학 한 스푼의 아빠=con_t.
메이 숙모 장면은 조용하게: 다치거나 쓰러지는 모습 없이 하트·눈물·별빛으로만.
음성: Release story-marvel-09 녹음 그대로(새 녹음 없음). 영상에는 비명 음절 3곳만 차분하게 맞춘 사본 marvel09_voice_soft.wav
      (scripts/calm_fix_09.py, 길이 같음 → 시간표 그대로) 를 쓴다.
그림: spiderman.px.js → node animation/marvel/pxbuild_09.mjs animation/marvel/spiderman.px.js
    python3 animation/marvel/long_09.py --list | --measure | --preview | --frames 12 300 | --sheet | --encode720 | (없음: 최종 렌더)
"""
import json, math, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cutengine as E
from cutengine import L3
import long_04, long_05, long_06            # 4~6편 소품(포털·번개·별·하트·눈물·사람들·주황 포털 …)과 배경 움직임 설정
from long_05 import S, alt, resolve, G, HY

C, lerp, ease = L3.C, L3.lerp, L3.ease
L3.COL.update({"q": "#7fc8a0", "Q": "#4c8c74", "A": "#d86a9a", "S": "#d39a72", "H": "#3a2414"})       # 그림(px.js)과 같은 색 이름

# ---------------------------------------------------------------- 9편 소품 (그 자리에서만 그림, 화면 번쩍임 없음)
def P_screen(cv, d, x, y, u, T, lines=("SPIDER-MAN", "IS", "PETER PARKER")):
    """큰 전광판 글자 (bg9_board 화면 안)."""
    for j, t in enumerate(lines): d.text((x + 41 - len(t) * 3, y + 4 + j * 11), t, fill=C("f" if j != 1 else "w"))
def P_letter(cv, d, x, y, u, T, no=1):
    d.rectangle((x, y, x + 18, y + 12), fill=C("w"), outline=C("k")); d.line((x, y, x + 9, y + 6, x + 18, y), fill=C("W"))
    if no: d.line((x + 4, y + 3, x + 14, y + 11), fill=C("r"), width=2); d.line((x + 14, y + 3, x + 4, y + 11), fill=C("r"), width=2)
def P_rune(cv, d, x, y, u, T, stage=0):
    """바닥 마법 원. stage 0 = 반듯, 1 = 기울어 꼬임(정지 그림), 2 = 조각남."""
    rx, ry = 40, 8
    if stage == 0:
        d.ellipse((x - rx, y - ry, x + rx, y + ry), outline=C("o")); d.ellipse((x - rx + 6, y - ry + 2, x + rx - 6, y + ry - 2), outline=C("O"))
        for q in range(8): a = q * math.pi / 4 + T * 0.8; d.point((round(x + math.cos(a) * (rx - 3)), round(y + math.sin(a) * (ry - 1))), fill=C("f"))
    elif stage == 1:
        d.polygon([(x - rx, y - 2), (x - 10, y - ry - 6), (x + rx, y - 4), (x + 12, y + ry + 4)], outline=C("o")); d.ellipse((x - 26, y - 10, x + 30, y + 6), outline=C("O"))
    else:
        for q in range(6): a = q * math.pi / 3; cx, cy = x + math.cos(a) * 30, y + math.sin(a) * 7; d.arc((cx - 8, cy - 3, cx + 8, cy + 3), 0, 160, fill=C("o"))
def P_mbox(cv, d, x, y, u, T):
    d.rectangle((x, y, x + 12, y + 12), fill=C("J"), outline=C("o")); d.rectangle((x + 3, y + 3, x + 9, y + 9), outline=C("O"))
    if int(T * 3) % 2: d.point((x + 6, y - 3), fill=C("f"))
def P_carthrow(cv, d, x, y, u, T, x1=0, y1=0, arc=0):
    """쇠 다리가 들어 던진 자동차 (사람 쪽이 아니라 빈 길로 떨어짐)."""
    xx = lerp(x, x1, ease(u)); yy = lerp(y, y1, ease(u)) - math.sin(u * math.pi) * arc
    d.rectangle((xx, yy, xx + 26, yy + 8), fill=C("b"), outline=C("k")); d.rectangle((xx + 5, yy - 5, xx + 19, yy), fill=C("c"), outline=C("k"))
    d.ellipse((xx + 2, yy + 5, xx + 8, yy + 11), fill=C("k")); d.ellipse((xx + 18, yy + 5, xx + 24, yy + 11), fill=C("k"))
def P_chip(cv, d, x, y, u, T, fixed=0):
    d.rectangle((x, y, x + 10, y + 7), fill=C("d"), outline=C("e"))
    for q in range(4): d.line((x + 1 + q * 3, y + 7, x + 1 + q * 3, y + 9), fill=C("W"))
    d.point((x + 5, y + 3), fill=C("g" if fixed else ("r" if int(T * 4) % 2 else "R")))
def P_skycrack(cv, d, x, y, u, T, n=3):
    for j in range(n):
        cx = 20 + j * 62; pts = [(cx, 2), (cx + 6, 12), (cx - 2, 20), (cx + 5, 30)]
        d.line(pts, fill=C("V"), width=2); d.line(pts, fill=C("C"))
        if int(T * 2 + j) % 3 == 0: d.point((cx + 3, 16), fill=C("f"))
def P_lightfall(cv, d, x, y, u, T, stage=1):
    """하얀 눈 같은 빛 (단계마다 고정된 개수, 천천히 내려옴)."""
    for j in range(stage * 40):
        px = (j * 37 + 11) % 192; py = ((j * 23) + T * (6 + j % 3)) % 100; d.point((px, py), fill=C("C" if j % 3 else "c"))
def P_coffee(cv, d, x, y, u, T):
    d.rectangle((x, y, x + 6, y + 8), fill=C("w"), outline=C("k")); d.rectangle((x + 6, y + 2, x + 8, y + 5), outline=C("k"))
    for q in range(2): d.point((x + 2 + q * 2, y - 2 - int(T * 3 + q) % 3), fill=C("W"))
def P_sewing(cv, d, x, y, u, T):
    d.rectangle((x, y + 8, x + 26, y + 12), fill=C("e"), outline=C("k")); d.rectangle((x, y, x + 6, y + 8), fill=C("e"), outline=C("k")); d.rectangle((x, y, x + 22, y + 4), fill=C("e"), outline=C("k"))
    d.line((x + 20, y + 4, x + 20, y + 8 - int(T * 8) % 2), fill=C("W")); d.rectangle((x + 8, y + 9, x + 18, y + 11), fill=C("r" if True else "b"))
def P_spider(cv, d, x, y, u, T):
    d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=C("k")); d.ellipse((x + 1, y - 1, x + 4, y + 2), fill=C("r"))
    for q in (-1, 1):
        for k in range(4): d.line((x, y, x - 4 + k * 3, y + q * 4), fill=C("k"))
def P_sense(cv, d, x, y, u, T):
    for q in range(3): r = 3 + q * 3 + int(T * 6) % 2; d.arc((x - r, y - r, x + r, y + r), 200, 340, fill=C("f"))
def P_wallweb(cv, d, x, y, u, T):
    for k in range(6): a = k * math.pi / 3; d.line((x, y, x + math.cos(a) * 12, y + math.sin(a) * 12), fill=C("w"))
    for r in (4, 8, 12): d.polygon([(x + math.cos(k * math.pi / 3) * r, y + math.sin(k * math.pi / 3) * r) for k in range(6)], outline=C("W"))
def P_steel(cv, d, x, y, u, T):
    d.rectangle((x, y, x + 40, y + 4), fill=C("e"), outline=C("k")); d.line((x + 2, y + 1, x + 38, y + 1), fill=C("W")); d.text((x + 6, y + 7), "STEEL", fill=C("W"))
def P_silk(cv, d, x, y, u, T, stretch=0.0):
    w = 40 + stretch * 30; d.line((x, y, x + w, y), fill=C("w")); d.line((x, y + 1, x + w, y + 1), fill=C("W")); d.text((x + 4, y + 4), "SILK", fill=C("w"))
def P_bug(cv, d, x, y, u, T, x1=None):
    xx = x if x1 is None else lerp(x, x1, ease(u)); d.ellipse((xx - 3, y - 2, xx + 3, y + 2), fill=C("k"))
    w = 3 if int(T * 12) % 2 else 1; d.line((xx - 1, y - 2, xx - 4, y - 2 - w), fill=C("c")); d.line((xx + 1, y - 2, xx + 4, y - 2 - w), fill=C("c"))
def P_worm(cv, d, x, y, u, T):
    for q in range(5): d.ellipse((x + q * 5, y + (q % 2), x + q * 5 + 6, y + 6 + (q % 2)), fill=C("w"), outline=C("W"))
    d.point((x + 26, y + 2), fill=C("k"))
def P_germ(cv, d, x, y, u, T):
    for q in range(3):
        cx, cy = x + q * 14, y + (q % 2) * 6; d.ellipse((cx - 5, cy - 3, cx + 5, cy + 3), fill=C("q"), outline=C("Q")); d.line((cx + 5, cy, cx + 8, cy - 2 + int(T * 6 + q) % 3), fill=C("Q"))
def P_shirt(cv, d, x, y, u, T):
    d.polygon([(x, y + 4), (x + 6, y), (x + 18, y), (x + 24, y + 4), (x + 20, y + 9), (x + 18, y + 7), (x + 18, y + 26), (x + 6, y + 26), (x + 6, y + 7), (x + 4, y + 9)], fill=C("w"), outline=C("W"))
    for q in range(3): d.line((x + 8, y + 10 + q * 5, x + 16, y + 10 + q * 5), fill=C("W"))
def P_needle(cv, d, x, y, u, T):
    d.line((x, y, x + 18, y + 10), fill=C("W")); d.ellipse((x - 2, y - 2, x + 2, y + 2), outline=C("e")); d.text((x - 4, y + 10), "THREAD", fill=C("w"))
def P_drain(cv, d, x, y, u, T):
    d.rectangle((x, y, x + 14, y + 10), fill=C("e"), outline=C("k")); d.rectangle((x + 3, y + 2, x + 11, y + 6), fill=C("c" if int(T * 4) % 2 else "n"))
def P_vial9(cv, d, x, y, u, T, col="g"):
    d.rectangle((x, y, x + 4, y + 9), fill=C(col), outline=C("k")); d.rectangle((x, y - 2, x + 4, y), fill=C("W")); d.point((x + 1, y + 2), fill=C("C"))
def P_halo(cv, d, x, y, u, T):
    """하늘나라로: 위로 올라가는 작은 별빛과 하트 (사람 모습 없이)."""
    for j in range(8): yy = y - ((T * 6 + j * 9) % 50); d.point((x + (j * 7) % 30 - 15, yy), fill=C("f" if j % 2 else "w"))
for _n, _f in list(globals().items()):
    if _n.startswith("P_"): L3.PROPS[_n[2:]] = _f
L3.AMB.update({"bg9_queens": "day", "bg9_board": "city", "bg9_school": "day", "bg9_spell": "dust", "bg9_bridge": "day", "bg9_cells": "dust", "bg9_condo": "dust",
               "bg9_house": "dust", "bg9_roof": "stars", "bg9_liberty": "stars", "bg9_cafe": "dust", "bg9_webs": "stars", "bg9_room": "dust"})

SPECS = [
 # ---- 1장면 인트로
 S("bg_title", [[(0, -50, G, "walk:spd"), (0.35, 70, G, "walk:spd"), (0.4, 70, G, "spd_u")]], [("text", "@1", 1, 40, 14, "NO WAY HOME", "f"), ("tw", 0.42, 90, 36)], [(0.4, "pop"), ("@1", "ting")]),
 S("bg9_roof", [[(0, 70, G, "spd_s"), (0.3, 70, G, "spd_web")]], [("prop", 0.3, 1, "webline", 112, 66, 190, 10), ("bubble", 0, 0.3, 40, 20, "REMEMBER?"), ("prop", "@1", 1, "people", 130, 30, 1)], [(0.3, "pew")]),
 S("bg_ruins", [[(0, 20, G, "spd_s"), (0.4, 20, G, "spd_u")], [(0, 120, G, "irn_end_s!")]], [("prop", 0.4, 1, "heart2", 96, 30), ("tw", 0.3, 70, 30)], [(0.4, "ting")]),
 S("bg9_queens", [[(0, 70, G, "spd_s")] + alt(70, G, ["spd_s", "spd_u"], 0.3, 1, 4)], [("text", 0.1, 1, 50, 14, "BIGGEST DAY", "f")], [(0.1, "pop")]),
 S("bg_title", [[(0, 20, G, "spd_s")], [("@0+0.4", 140, 40, "ock_u!")], [("@0+0.7", 66, 6, "gob_fly!")]], [("prop", 0.1, 1, "portal", 140, 60, 20), ("text", "@1", 1, 30, 14, "START!", "f")], [("@0+0.4", "power"), ("@1", "ting")]),
 # ---- 2장면 스파이더맨은 누구?
 S("bg9_queens", [[(0, -50, G, "walk:ptc"), (0.3, 60, G, "walk:ptc"), (0.35, 60, G, "ptc_s"), ("@1", 60, G, "ptc_u")]], [("bubble", 0.05, "@1", 40, 20, "WHO?"), ("text", "@1", 1, 110, 30, "PETER PARKER", "f"), ("text", "@2", 1, 110, 44, "QUEENS", "c")], [("@1", "ting")]),
 S("bg9_queens", [[(0, 60, G, "ptc_s"), (0.3, 60, G, "ptc_u"), (0.6, 140, 30, "spd_s"), (0.8, 140, 30, "spd_u")]], [("prop", 0.05, 0.3, "spider", 90, 60), ("prop", 0.3, 0.6, "spider", 74, 52), ("prop", 0.6, 1, "wallweb", 150, 30), ("text", 0.8, 1, 40, 20, "STRONG!", "f")],
   [(0.3, "boing"), (0.6, "pop"), (0.8, "ting")]),
 S("bg9_queens", [[(0, 60, G, "spd_s"), ("@1", 60, G, "spd_web")]], [("prop", 0.1, "@1", "sense", 84, 34), ("prop", "@1", 1, "webline", 102, 66, 190, 30), ("text", 0.1, "@1", 120, 20, "TINGLE", "f")], [(0.1, "power"), ("@1", "pew")]),
 S("bg9_queens", [[(0, 30, G, "ptc_s")], [(0, 110, G, "may_s!"), ("@1", 110, G, "may_t!")]], [("prop", 0.2, 1, "heart2", 86, 30)], [(0.2, "pop")]),
 S("bg9_queens", [[(0, 30, G, "ptc_s"), ("@2", 30, G, "ptc_u")], [(0, 110, G, "may_t!")]], [("bubble", 0, "@2", 60, 16, "HELP OTHERS"), ("prop", "@2+0.5", 1, "heart2", 50, 24)], [("@2", "ting")]),
 S("bg9_queens", [[(0, 20, G, "spd_s"), (0.3, 70, G, "walk:spd"), (0.5, 70, G, "spd_u")], [(0, 140, G, "may_s!")]], [("prop", 0.5, 1, "heart2", 118, 30), ("bubble", "@1", 1, 50, 18, "WHO IS HE?")], [(0.5, "ting")]),
 # ---- 3장면 정체가 밝혀지다
 S("bg9_board", [[(0, 30, G, "spd_s"), ("@1", 30, G, "spd_u")]], [("text", 0, "@1", 70, 60, "OH NO!", "r"), ("prop", "@1", 1, "screen", 55, 11, ("FAKE", "VIDEO", "!!!"))], [(0.05, "bonk")]),
 S("bg9_board", [[(0, 30, G, "spd_s")]], [("prop", 0, 1, "screen", 55, 11, ("WHO IS", "SPIDER-MAN", "?")), ("prop", "@1", 1, "people", 100, 80, 0)], [("@1", "pop")]),
 S("bg9_board", [[(0, 30, G, "ptr_s"), ("@1", 30, G, "ptr_u")]], [("prop", 0, 1, "screen", 55, 11), ("bubble", "@1", 1, 90, 60, "NOT TRUE!")], [(0.05, "bonk"), ("@1", "pop")]),
 S("bg9_queens", [[(0, 70, G, "ptc_sad"), ("@1", 70, G, "ptc_s")]], [("prop", 0, "@1", "people", 2, 74, 0), ("prop", 0, "@1", "people", 120, 74, 0), ("text", 0.1, "@1", 60, 14, "PETER!", "r")], [(0.1, "pop")]),
 # ---- 4장면 대학교에 떨어진 친구들
 S("bg9_school", [[(0, 20, G, "ptc_sad")], [(0, 74, G, "ned_s")], [("@1", 130, G, "mj_s!")]], [("text", 0, "@1", 60, 14, "SAD NEWS", "W")], [("@1", "pop")]),
 S("bg9_school", [[(0, 20, G, "ptc_sad")], [(0, 74, G, "ned_s")], [(0, 130, G, "mj_s!")]], [("prop", 0.05, 1, "letter", 80, 30, 1), ("prop", 0.05, 1, "letter", 136, 30, 1), ("prop", "@1", 1, "tear", 30, 30), ("text", "@2", 1, 20, 14, "MY FAULT...", "W")], [(0.05, "bonk")]),
 # ---- 5장면 닥터 스트레인지의 마법
 S("bg9_spell", [[(0, -50, G, "walk:ptc"), (0.4, 20, G, "walk:ptc"), (0.45, 20, G, "ptc_s")], [(0, 130, G, "dst_s!")]], [("text", 0.1, "@1", 60, 14, "DR. STRANGE", "o")], [(0.45, "pop")]),
 S("bg9_spell", [[(0, 20, G, "ptc_s")], [(0, 130, G, "dst_s!"), ("@1", 130, G, "dst_t!")]], [("bubble", 0, "@1", 40, 20, "FORGET ME?"), ("bubble", "@1", 1, 100, 20, "OK!")], [("@1", "ting")]),
 S("bg9_spell", [[(0, 20, G, "ptc_s")], [(0, 130, G, "dst_magic!")]], [("prop", 0.1, 1, "rune", 96, 90, 0)], [(0.1, "power")]),
 S("bg9_spell", [[(0, 20, G, "ptc_s"), ("@1", 20, G, "ptc_t")], [(0, 130, G, "dst_magic!")]], [("prop", 0, 1, "rune", 96, 90, 0), ("bubble", "@1", 1, 30, 20, "WAIT!")], [("@1", "pop")]),
 S("bg9_spell", [alt(20, G, ["ptc_t", "ptc_u"], 0, 1, 4), [(0, 130, G, "dst_magic!")]], [("prop", 0, 1, "rune", 96, 90, 0), ("bubble", 0, "@1", 30, 16, "MJ!"), ("bubble", "@1", 1, 30, 16, "NED! MAY!")], [("@1", "pop")]),
 S("bg9_spell", [[(0, 20, G, "ptc_t"), ("@1", 20, G, "ptc_s")], [(0, 130, G, "dst_magic!"), ("@1", 130, G, "dst_t!")]], [("bubble", 0, "@1", 30, 16, "HAPPY TOO!"), ("prop", 0, "@1", "rune", 96, 90, 0), ("prop", "@1", 1, "rune", 96, 90, 1)], [("@1", "boing")]),
 S("bg9_spell", [[(0, 20, G, "ptc_s")], [(0, 130, G, "dst_magic!"), ("@1", 130, G, "dst_s!")]], [("prop", 0, "@0+0.7", "rune", 96, 90, 1), ("prop", "@0+0.7", 1, "rune", 96, 90, 2), ("text", "@0+0.7", "@1", 80, 40, "POOF", "o")], [("@0+0.7", "pop")]),
 S("bg9_spell", [[(0, 20, G, "ptc_s")], [(0, 130, G, "dst_t!")]], [("prop", "@1", 1, "portal", 96, 40, 22), ("prop", "@1", 1, "people", 60, 8, 0)], [("@1", "power")]),
 S("bg9_spell", [[(0, 20, G, "ptc_s")], [(0, 130, G, "dst_t!")]], [("text", 0.05, "@1", 60, 14, "MULTIVERSE", "V"), ("prop", "@1", 1, "portal", 96, 40, 22), ("prop", "@1", 1, "portal", 60, 30, 18), ("prop", "@1", 1, "portal", 124, 30, 18)], [(0.05, "ting"), ("@1", "power")]),
 # ---- 6장면 다리 위의 문어 박사
 S("bg9_bridge", [[(0, -50, G, "walk:spd"), (0.4, 20, G, "walk:spd"), (0.45, 20, G, "spd_s")], [("@1", 200, G, "walk:ock!"), ("@1+0.8", 130, G, "walk:ock!"), (1, 130, G, "ock_s!")]], [("text", 0.05, "@1", 60, 14, "BRIDGE", "f")], [("@1", "power")]),
 S("bg9_bridge", [[(0, 20, G, "spd_s")], [(0, 130, G, "ock_s!"), ("@1", 130, G, "ock_u!"), ("@2", 130, G, "ock_t!")]], [("text", 0, "@1", 70, 14, "DOC OCK", "g"), ("prop", "@1", "@2", "carthrow", 150, 14, 150, 14), ("prop", "@2", 1, "carthrow", 150, 14, 176, 80, 10)], [("@1", "clang"), ("@2+0.6", "bonk")]),
 S("bg9_bridge", [[(0, 20, G, "spd_s"), ("@1", 30, G, "ptr_s")], [(0, 130, G, "ock_t!"), ("@1", 130, G, "ock_s!")]], [("prop", 0, 1, "carthrow", 170, 80, 170, 80), ("text", "@1", 1, 60, 14, "?!", "f")], [("@1", "pop")]),
 S("bg9_bridge", [[(0, 30, G, "ptr_s")], [(0, 130, G, "ock_s!")]], [("bubble", 0, "@1", 90, 20, "NOT MY PETER?"), ("prop", "@1", 1, "portal", 150, 24, 18), ("prop", "@1", 1, "people", 140, 18, 0)], [(0.05, "boing")]),
 S("bg9_bridge", [[(0, 30, G, "ptr_s")], [(0, 130, G, "ock_s!")]], [("prop", 0, 1, "portal", 96, 30, 20), ("text", 0.2, 1, 64, 14, "OTHER PETER", "c")], [(0.2, "ting")]),
 # ---- 7장면 다른 우주의 손님들
 S("bg9_roof", [[(0, 10, G, "ptr_s")], [("@1", 220, 20, "fly:gob_fly!"), ("@1+0.5", 140, 20, "gob_fly!")], [("@1+0.7", 66, G, "elc_zap")]], [("text", 0, "@1", 60, 14, "MORE GUESTS", "f"), ("prop", "@1+0.7", 1, "bolt", 120, 80, 20)], [("@1+0.3", "pop"), ("@1+0.7", "power")]),
 S("bg9_roof", [[(0, 10, G, "ptr_s")], [(0, 60, G, "snd_sand"), (0.5, 60, G, "snd_s")], [(0.4, 140, G, "liz_s!")]], [("text", 0, 0.5, 70, 14, "SANDMAN", "x"), ("text", 0.5, 1, 120, 14, "LIZARD", "g")], [(0.05, "pop"), (0.45, "pop")]),
 S("bg9_cells", [[(0, 8, G, "ock_s")], [(0, 56, G, "gob_s")], [(0, 100, G, "elc_s")], [(0, 144, G, "liz_s!")]], [("text", 0.1, 1, 60, 6, "VILLAINS", "r")], [(0.1, "clang")]),
 S("bg9_cells", [[(0, 20, G, "dst_t"), (0.5, 20, G, "dst_magic")], [(0, 130, G, "ptr_s!")]], [("prop", 0.5, 1, "portal", 96, 40, 18), ("bubble", 0.05, 0.5, 60, 20, "GO HOME")], [(0.5, "power")]),
 S("bg9_cells", [[(0, 20, G, "ptr_s"), ("@1", 20, G, "ptr_t")], [(0, 130, G, "ock_s!")]], [("text", "@1", 1, 60, 14, "IF THEY GO BACK...", "W")], [("@1", "pop")]),
 S("bg9_cells", [[(0, 20, G, "ptr_s")], [(0, 130, G, "ock_s!")]], [("prop", 0.1, 1, "people", 60, 30, 1), ("prop", 0.3, 1, "tear", 32, 34)], [(0.1, "ting")]),
 # ---- 8장면 고쳐 주자!
 S("bg9_cells", [[(0, 70, G, "ptr_s"), ("@1", 70, G, "ptr_t")]], [("prop", 0, "@1", "sense", 94, 20), ("bubble", "@1", 1, 100, 20, "NOT BAD AT FIRST")], [(0.1, "pop")]),
 S("bg9_cells", [[(0, 20, G, "ptr_s")], [(0, 120, G, "ock_s!")]], [("prop", 0.1, 1, "chip", 100, 30, 0), ("text", 0.5, 1, 60, 14, "BROKEN CHIP", "r")], [(0.1, "power")]),
 S("bg9_cells", [[(0, 20, G, "ptr_s")], [(0, 120, G, "gob_s!")]], [("prop", 0.1, 1, "vial9", 100, 50, "v"), ("bubble", 0.4, 1, 110, 14, "BAD VOICE")], [(0.1, "pop")]),
 S("bg9_condo", [[(0, 20, G, "ptr_s"), ("@0+0.5", 20, G, "ptr_u")], [("@1", 120, G, "may_s!"), ("@2", 120, G, "may_t!")]], [("text", 0.1, "@1", 60, 14, "FIX THEM!", "f"), ("prop", "@2", 1, "heart2", 96, 30)], [("@0+0.5", "ting"), ("@2", "pop")]),
 # ---- 9장면 마법 상자와 문어 박사
 S("bg9_cells", [[(0, 20, G, "ptr_s")], [(0, 130, G, "dst_t!"), ("@1", 130, G, "dst_s!")]], [("bubble", 0, 1, 90, 20, "TOO RISKY!")], [(0.05, "bonk")]),
 S("bg9_cells", [[(0, 20, G, "dst_t"), (0.3, 20, G, "dst_s")], [(0, 120, G, "ptr_s!"), (0.4, 200, G, "walk:ptr"), ("@1", 140, G, "ptr_s!")]], [("prop", 0, 0.3, "mbox", 60, 50), ("prop", 0.3, 1, "mbox", 150, 30), ("text", "@1", 1, 30, 14, "FIX ONE BY ONE", "f")],
   [(0.3, "boing"), ("@1", "pop")]),
 S("bg9_condo", [[(0, 20, G, "ptr_s")], [(0, 120, G, "ock_s!"), ("@1", 120, G, "ock_calm!")]], [("prop", 0, "@1", "chip", 90, 34, 0), ("prop", "@1", 1, "chip", 90, 34, 1), ("tw", "@1", 140, 30)], [("@0+0.5", "power"), ("@1", "ting")]),
 S("bg9_condo", [[(0, 20, G, "ptr_s")], [(0, 120, G, "ock_calm_t!")]], [("prop", 0, 1, "chip", 90, 34, 1), ("prop", "@1", 1, "heart2", 96, 26)], [("@1", "pop")]),
 # ---- 10장면 그린 고블린과 메이 숙모 (조용하게)
 S("bg9_condo", [[(0, 20, G, "ptr_s")], [(0, 120, G, "nor_s!"), ("@1", 120, G, "nor_t!")]], [("text", 0, "@1", 60, 14, "PROBLEM", "r"), ("bubble", "@1", 1, 70, 18, "I'M GOOD")], [(0.05, "bonk")]),
 S("bg9_condo", [[(0, 20, G, "ptr_s")], [(0, 120, G, "nor_s!"), ("@0+0.6", 120, G, "gob_s!"), ("@1", 120, G, "gob_t!")]], [("prop", "@0+0.6", 1, "vial9", 100, 40, "v")], [("@0+0.6", "boing")]),
 S("bg9_condo", [[(0, 20, G, "ptr_s")], [(0, 120, G, "gob_laugh!~"), ("@1", 120, G, "gob_t!")]], [("text", 0, "@1", 70, 14, "HA HA HA", "g")], [(0.05, "boing")]),
 S("bg9_condo", [[(0, 20, G, "ptr_s"), ("@1", 20, G, "spd_sad")], [(0, 120, G, "gob_s!"), (0.4, 220, 30, "fly:gob_fly!")], [("@1", 70, G, "may_s")]], [("prop", 0.05, 0.4, "people", 140, 70, 1), ("prop", "@1", 1, "heart2", 96, 30)], [(0.05, "clang")]),
 S("bg9_condo", [[(0, 20, G, "spd_sad")], [(0, 70, G, "may_hug")]], [("prop", 0, 1, "heart2", 66, 30), ("bubble", "@1", 1, 90, 20, "HELP OTHERS")], [(0.05, "ting")]),
 S("bg9_condo", [[(0, 20, G, "spd_sad")]], [("prop", 0, 1, "halo", 90, 60), ("prop", 0.1, 1, "heart2", 96, 24), ("prop", "@1", 1, "tear", 32, 34), ("text", "@1", 1, 60, 14, "THANK YOU, MAY", "W")], [(0.1, "ting")]),
 # ---- 11장면 네드의 마법과 형님들
 S("bg9_house", [[(0, 30, G, "ned_s"), ("@1", 30, G, "ned_magic")], [(0, 120, G, "mj_s!")]], [("text", 0.05, "@1", 60, 14, "NED?", "o"), ("prop", "@1+0.4", 1, "portals", 96, 60, 1)], [("@1", "power")]),
 S("bg9_house", [[(0, 30, G, "ned_magic")], [(0, 150, G, "mj_s!")]], [("prop", 0, 1, "portal", 96, 66, 24), ("text", 0.05, "@1", 60, 14, "PORTAL!", "o")], [(0.05, "pop")]),
 S("bg9_house", [[(0, 30, G, "ned_magic")], [(0, 150, G, "mj_s!")], [("@0+0.3", 96, G, "walk:sp2"), ("@0+0.7", 96, G, "sp2_s")]], [("prop", 0, "@0+0.7", "portal", 120, 66, 24), ("bubble", "@1", 1, 40, 18, "RED AND BLUE?")], [("@0+0.3", "pop")]),
 S("bg9_house", [[(0, 30, G, "ned_s")], [(0, 96, G, "sp2_s")], [("@0+0.4", 150, G, "walk:sp3"), ("@0+0.8", 150, G, "sp3_s")]], [("prop", 0, "@0+0.8", "portal", 168, 66, 24), ("bubble", "@1", 1, 20, 18, "ANOTHER ONE!")], [("@0+0.4", "pop")]),
 S("bg9_house", [[(0, 30, G, "ned_u")], [(0, 96, G, "sp2_t"), ("@2", 96, G, "sp2_u")], [(0, 150, G, "sp3_s"), ("@2", 150, G, "sp3_u")]], [("bubble", "@1", "@2", 76, 18, "WE ARE PETER"), ("text", "@2", 1, 60, 14, "SPIDER-MEN!", "r")], [("@1", "ting"), ("@2", "power")]),
 # ---- 12장면 형님 스파이더맨 둘
 S("bg9_roof", [[(0, 10, G, "spd_s")], [(0, 70, G, "sp2_s"), ("@1", 70, G, "sp2_web")], [(0, 140, G, "sp3_s!")]], [("text", 0, "@1", 60, 14, "BIG BROTHERS", "f"), ("prop", "@1+0.2", 1, "webline", 112, 66, 190, 20)], [("@1+0.2", "pew")]),
 S("bg9_roof", [[(0, 10, G, "spd_s")], [(0, 70, G, "sp2_s")], [(0, 140, G, "sp3_u!"), ("@0+0.4", 140, G, "sp3_s!")]], [("text", 0.05, "@1", 110, 20, "HA HA", "f"), ("prop", "@1", 1, "tear", 92, 34), ("prop", "@1", 1, "tear", 162, 34)], [(0.05, "boing")]),
 S("bg9_roof", [[(0, 10, G, "ptr_s")], [(0, 70, G, "sp2_t")], [(0, 140, G, "sp3_s!")]], [("prop", 0.1, 1, "heart2", 52, 26), ("bubble", "@1", 1, 80, 18, "US TOO...")], [(0.1, "pop")]),
 S("bg9_roof", [[(0, 10, G, "ptr_s"), ("@1", 10, G, "ptr_u")], [(0, 70, G, "sp2_t"), ("@1", 70, G, "sp2_u")], [(0, 140, G, "sp3_s!"), ("@1", 140, G, "sp3_u!")]], [("bubble", 0, "@1", 60, 18, "NEVER QUIT"), ("text", "@1", 1, 60, 14, "TEAM 3!", "f")], [("@1", "ting")]),
 # ---- 13장면 자유의 여신상 (쇼츠 구간)
 S("bg9_liberty", [[(0, 4, G, "spd_s")], [(0, 44, G, "sp2_s")], [(0, 84, G, "sp3_s")]], [("text", 0.05, 1, 20, 14, "STATUE OF LIBERTY", "q")], [(0.05, "ting")]),
 S("bg9_liberty", [[(0, 4, G, "spd_s")], [(0, 44, G, "sp2_s")], [(0, 84, G, "sp3_s")]], [("bubble", 0.1, 1, 20, 14, "X-MEN 1?"), ("prop", 0.3, 1, "label", 20, 30, "MAGNETO", "v")], [(0.1, "pop")]),
 S("bg9_liberty", [[(0, 4, G, "spd_s")], [(0, 44, G, "sp2_s")], [(0, 84, G, "sp3_s")], [("@1", 220, G, "walk:liz!"), (1, 160, G, "walk:liz!")]], [("glow", 0.05, "@1", 122, 34, 4, 12, "f"), ("text", "@1", 1, 20, 14, "HERE THEY COME", "r")], [(0.05, "ting"), ("@1", "clang")]),
 S("bg9_liberty", [[(0, 20, G, "spd_s"), (0.2, 50, G, "walk:spd"), (0.3, 50, G, "spd_s"), (0.45, 50, 56, "tum:spd_s"), (0.6, 40, G, "spd_s")], [(0, 80, G, "sp2_s!"), (0.2, 60, G, "walk:sp2!"), (0.3, 66, G, "sp2_s!")], [(0, 160, G, "elc_zap!")]],
   [("pow", 0.3, 60, 50, "W"), ("stars", 0.35, "@1", 56, 34), ("bubble", "@1", 1, 30, 16, "NEW PLAN!")], [(0.3, "bonk"), ("@1", "pop")]),
 S("bg9_liberty", [[(0, 0, G, "spd_s"), (0.2, 0, G, "spd_web")], [(0, 58, G, "sp2_s"), ("@0+0.5", 58, G, "sp2_web")], [(0, 116, G, "sp3_s"), ("@0+0.8", 116, G, "sp3_web")]],
   [("text", 0.05, 0.2, 40, 14, "1", "f"), ("text", "@0+0.5", "@0+0.8", 70, 14, "2", "f"), ("text", "@0+0.8", "@1", 100, 14, "3!", "f"), ("text", "@1", 1, 30, 14, "TEAMWORK!", "f")], [(0.05, "ting"), ("@0+0.5", "ting"), ("@0+0.8", "ting"), ("@1", "power")]),
 S("bg9_liberty", [[(0, 20, G, "spd_s")], [(0, 90, G, "elc_s!"), (0.4, 90, G, "elc_ok_s!")], [("@0+0.55", 150, G, "liz_s!"), (0.85, 150, G, "con_s!")]], [("prop", 0.1, 0.4, "drain", 70, 70), ("prop", "@0+0.6", 0.85, "vial9", 140, 60, "g"), ("tw", 0.4, 100, 40), ("tw", 0.85, 160, 40)],
   [(0.4, "ting"), (0.85, "ting")]),
 S("bg9_liberty", [[(0, 20, G, "sp2_s")], [(0, 80, G, "snd_sand!"), ("@0+0.6", 80, G, "snd_ok_s!")], [("@1", 200, G, "walk:ock!"), ("@1+0.6", 140, G, "walk:ock!"), (1, 140, G, "ock_help!")]], [("prop", 0.1, "@0+0.6", "heart2", 70, 30), ("tw", "@0+0.6", 100, 40), ("text", "@1+0.6", 1, 30, 14, "OCK HELPS!", "g")],
   [("@0+0.6", "ting"), ("@1+0.6", "pop")]),
 # ---- 14장면 화를 이기는 히어로
 S("bg9_liberty", [[(0, 20, G, "ptr_s")], [(0, 220, 30, "fly:gob_fly!"), (0.4, 130, 30, "gob_fly!")]], [("text", 0.4, 1, 60, 14, "LAST ONE", "g"), ("prop", "@1", 1, "heart2", 40, 26)], [(0.4, "power")]),
 S("bg9_liberty", [[(0, 20, G, "ptr_u")], [(0, 130, G, "gob_s!")], [("@1", 70, G, "sp3_hold")]], [("text", 0, "@1", 60, 14, "TOO ANGRY!", "r"), ("bubble", "@1+0.4", 1, 60, 16, "STOP!")], [(0.05, "bonk"), ("@1", "pop")]),
 S("bg9_liberty", [[(0, 20, G, "ptr_s")], [(0, 70, G, "sp3_t")], [(0, 130, G, "gob_s!")]], [("bubble", 0, "@1", 60, 16, "BE A HERO"), ("prop", "@1", 1, "heart2", 40, 26), ("text", "@1", 1, 30, 14, "BREATHE...", "c")], [("@1", "ting")]),
 S("bg9_liberty", [[(0, 20, G, "ptr_s")], [(0, 70, G, "sp3_s")], [(0, 130, G, "gob_s!"), (0.35, 130, G, "gob_dizzy!"), ("@1", 130, G, "nor_s!")]], [("prop", 0.05, 0.35, "vial9", 110, 60, "g"), ("stars", 0.35, "@1", 150, 34), ("tw", "@1", 150, 34)],
   [(0.35, "boing"), ("@1", "ting")]),
 # ---- 15장면 모두가 잊어버리는 주문
 S("bg9_liberty", [[(0, 20, G, "spd_s"), ("@1", 20, G, "spd_u")]], [("prop", 0.1, 1, "skycrack", 0, 0, 2), ("prop", "@1", 1, "portal", 96, 30, 18)], [(0.1, "clang")]),
 S("bg9_liberty", [[(0, 20, G, "spd_s")]], [("prop", 0, 1, "skycrack", 0, 0, 3), ("prop", 0, 1, "portal", 96, 30, 18), ("prop", 0.2, 1, "people", 50, 22, 0), ("text", "@1", 1, 96, 74, "TOO MANY!", "r")], [(0.2, "power")]),
 S("bg9_liberty", [[(0, 20, G, "ptr_s"), ("@1", 20, G, "ptr_t")], [(0, 130, G, "dst_s!")]], [("prop", 0, 1, "skycrack", 0, 0, 3), ("text", 0.05, "@1", 60, 14, "ONE WAY", "f"), ("bubble", "@1", 1, 60, 20, "FORGET PETER")], [("@1", "ting")]),
 S("bg9_liberty", [[(0, 20, G, "ptr_s")], [(0, 80, G, "mj_s")], [(0, 130, G, "ned_s")]], [("prop", 0, 1, "skycrack", 0, 0, 3), ("prop", "@1", 1, "heart2", 66, 26), ("bubble", "@1", 1, 90, 18, "BYE...")], [("@1", "pop")]),
 S("bg9_liberty", [[(0, 40, G, "ptr_t")], [(0, 100, G, "mj_s!")]], [("prop", 0.1, 1, "heart2", 86, 24), ("bubble", 0.2, 1, 20, 18, "I'LL FIND YOU")], [(0.2, "ting")]),
 S("bg9_liberty", [[(0, 20, G, "ptr_s")], [(0, 130, G, "dst_magic!")]], [("prop", 0, "@1", "rune", 96, 90, 0), ("prop", "@1", "@1+0.5", "lightfall", 0, 0, 1), ("prop", "@1+0.5", 1, "lightfall", 0, 0, 2)], [(0.05, "power"), ("@1", "ting")]),
 # ---- 16장면 카페와 새 옷
 S("bg9_cafe", [[(0, -50, G, "walk:ptc"), (0.4, 50, G, "walk:ptc"), (0.45, 50, G, "ptc_s")], [(0, 130, G, "mjc_s!"), ("@1", 130, G, "mjc_t!")]], [("prop", 0, 1, "lightfall", 0, 0, 1), ("bubble", "@1", 1, 90, 20, "HELLO, SIR")], [(0.45, "pop")]),
 S("bg9_cafe", [[(0, 50, G, "ptc_s"), ("@1", 50, G, "ptc_u")], [(0, 130, G, "mjc_s!")]], [("prop", "@1", 1, "coffee", 112, 70), ("bubble", 0, "@1", 30, 20, "I'M..."), ("prop", "@1+0.5", 1, "heart2", 96, 30)], [("@1", "ting")]),
 S("bg9_room", [[(0, 60, G, "ptc_sad"), ("@1", 60, G, "ptc_s"), ("@1+0.5", 60, G, "ptc_u")]], [("prop", 0.05, "@1", "heart2", 86, 26), ("prop", "@1", 1, "sewing", 120, 70), ("prop", "@1+0.5", 1, "text", 110, 56, "NEW SUIT", "f")],
   [("@1", "pop"), ("@1+0.5", "ting")]),
 S("bg9_room", [[(0, 60, G, "spd_s"), (0.4, 120, G, "spd_u"), (0.7, 220, 10, "fly:spd_web")]], [("prop", 0, 1, "sewing", 30, 58), ("prop", 0.7, 1, "webline", 180, 30, 192, 0)], [(0.4, "ting"), (0.7, "pew")]),
 S("bg9_queens", [[(0, 70, G, "spd_s"), (0.4, 70, G, "spd_u")], [(0.2, 140, G, "may_s!") if False else (0.2, 140, G, "hap_s!")]], [("prop", 0.4, 1, "heart2", 118, 30), ("text", 0.05, 1, 40, 14, "FRIENDLY NEIGHBOR", "f")], [(0.4, "ting")]),
 # ---- 17장면 과학 한 스푼: 거미줄의 힘
 S("bg9_webs", [[(0, 30, G, "spd_s"), ("@1", 30, G, "spd_web")]], [("text", 0, 1, 64, 13, "SCIENCE", "f"), ("prop", "@1", 1, "webline", 72, 66, 150, 36)], [(0.05, "ting"), ("@1", "pew")]),
 S("bg9_webs", [], [("text", 0, "@1", 30, 70, "STRONG!", "f"), ("prop", "@1", 1, "steel", 20, 70), ("prop", "@1", 1, "silk", 100, 70, 0), ("text", "@1+0.6", 1, 70, 84, "<", "r")], [(0.05, "ting"), ("@1+0.6", "pop")]),
 S("bg9_webs", [], [("prop", 0, "@1", "silk", 40, 70, 0), ("prop", "@1", "@2", "bug", 10, 64, 60), ("prop", "@2", 1, "silk", 40, 70, 0.6), ("prop", "@2", 1, "bug", 70, 72), ("text", "@2+0.5", 1, 40, 84, "CAUGHT!", "f")],
   [("@1", "pop"), ("@2", "boing")]),
 S("bg9_webs", [[(0, 40, G, "con_t")]], [("prop", 0, 1, "spider", 150, 36), ("prop", 0.3, 1, "heart2", 120, 50)], [(0.3, "pop")]),
 S("bg9_webs", [[(0, 40, G, "con_t"), (0.6, 40, G, "con_u")]], [("prop", 0, 1, "spider", 150, 36), ("bubble", 0.3, 1, 90, 60, "JUST LOOK!")], [(0.3, "ting")]),
 S("bg_science", [[(0, 30, G, "con_s")]], [("prop", 0.1, 1, "shirt", 100, 50), ("prop", 0.5, 1, "needle", 140, 50)], [(0.1, "pop"), (0.5, "pop")]),
 S("bg_science", [[(0, 30, G, "con_s")]], [("prop", 0, 1, "spider", 110, 60), ("prop", 0, 1, "spider", 140, 66), ("pow", 0.3, 126, 62, "W"), ("text", 0.4, 1, 100, 80, "NO FARM", "r")], [(0.3, "bonk")]),
 S("bg_science", [[(0, 30, G, "con_s"), ("@1", 30, G, "con_u")]], [("prop", 0.05, 1, "germ", 100, 50), ("prop", 0.4, 1, "worm", 140, 70), ("prop", "@1", 1, "silk", 100, 84, 0)], [(0.05, "pop"), ("@1", "ting")]),
 S("bg_science", [[(0, 30, G, "con_s"), (0.4, 30, G, "con_u")]], [("prop", 0.1, 1, "shirt", 110, 50), ("tw", 0.4, 122, 46), ("text", 0.5, 1, 100, 84, "SILK SHIRT!", "f")], [(0.4, "ting")]),
 # ---- 18장면 다음 편 예고
 S("bg_title", [[(0, 70, G, "dst_s"), ("@1", 70, G, "dst_magic")]], [("text", 0.05, 1, 20, 14, "NEXT", "f"), ("prop", "@2", 1, "portals", 28, 14, 5)], [("@1", "power")]),
 S("bg_title", [[(0, 70, G, "dst_magic"), ("@1", 70, G, "dst_u")]], [("prop", 0, 1, "portals", 28, 14, 5), ("text", 0.05, 1, 30, 30, "MULTIVERSE OF MADNESS", "V"), ("tw", "@1", 96, 30)], [("@1", "ting")]),
]

EP = E.Episode(rec="marvel-09", voice="marvel09_voice_soft.wav", out="marvel09_full.mp4", layout="long",
               specs=SPECS, label="마블 예습 9편 · 스파이더맨: 노 웨이 홈", group=9)
EP.sway, EP.logo, EP.rev = False, True, "9.0"
if len(EP.specs) == len(EP.cuts): resolve(EP)

# ---------------------------------------------------------------- 업로드용 720p (25MiB 이하, 넘으면 .part01 … 으로 분할)
LIMIT = 25 * 1024 * 1024
def encode720(src=None):
    src = src or EP.out; dst = EP.out.replace(".mp4", "_720p.mp4"); dur = EP.dur
    abr = 64; vbr = int((LIMIT * 8 * 0.94) / dur / 1000) - abr          # 6% 여유
    common = ["-vf", "scale=1280:720:flags=neighbor", "-c:v", "libx264", "-preset", "slow", "-tune", "animation", "-b:v", f"{vbr}k", "-maxrate", f"{vbr * 2}k", "-bufsize", f"{vbr * 4}k", "-pix_fmt", "yuv420p", "-g", "150"]
    log = os.path.join(EP.rec, "x264_2pass")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, *common, "-pass", "1", "-passlogfile", log, "-an", "-f", "mp4", os.devnull], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, *common, "-pass", "2", "-passlogfile", log, "-c:a", "aac", "-b:a", f"{abr}k", "-movflags", "+faststart", dst], check=True)
    size = os.path.getsize(dst); parts = []
    if size > LIMIT:                                                     # 넘으면 시간으로 나눈다 (각 조각 25MiB 이하)
        n = math.ceil(size / (LIMIT * 0.95)); seg = dur / n
        for k in range(n):
            p = dst.replace(".mp4", f".part{k + 1:02d}.mp4")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{k * seg:.3f}", "-t", f"{seg:.3f}", "-i", dst, "-c", "copy", "-movflags", "+faststart", p], check=True); parts.append(p)
    return dict(file=dst, mib=round(size / 1048576, 2), video_kbps=vbr, parts=parts)

# ---------------------------------------------------------------- 60컷 대조 시트 (소품·의상·인물 일관성)
def sheet(n=60, out=None):
    from PIL import Image, ImageDraw
    out = out or os.path.join(EP.rec, "marvel09_check_60cuts.png"); EP.preview = False
    idx = [round(i * (len(EP.cuts) - 1) / (n - 1)) for i in range(n)]
    tw, th = 320, 180; cols = 6; im = Image.new("RGB", (cols * tw, math.ceil(n / cols) * (th + 18)), "#111"); d = ImageDraw.Draw(im)
    for k, ci in enumerate(idx):
        c = EP.cuts[ci]; T = c["a"] + (c["b"] - c["a"]) * 0.62
        fr = EP.small(T).convert("RGB").resize((tw, th), Image.NEAREST); x, y = (k % cols) * tw, (k // cols) * (th + 18)
        im.paste(fr, (x, y + 18)); d.text((x + 4, y + 3), f"#{ci} {int(T // 60)}:{T % 60:04.1f} {EP.specs[ci]['bg']}", fill="#ffe033")
    im.save(out); return out, idx

def poses_table():
    """컷마다 나오는 인물 자세 이름 (의상 일관성 표)."""
    rows = []
    for ci, sp in enumerate(EP.specs):
        names = sorted({k[3].split(":")[-1].replace("~", "").rstrip("!") for keys in sp["a"] for k in keys if k[3]})
        rows.append((ci, sp["bg"], names))
    return rows

if __name__ == "__main__":
    a = sys.argv
    if "--sheet" in a: print(json.dumps(sheet(), ensure_ascii=False)); sys.exit()
    if "--encode720" in a: print(json.dumps(encode720(), ensure_ascii=False)); sys.exit()
    if "--poses" in a:
        for r in poses_table(): print(*r)
        sys.exit()
    E.main(EP)
