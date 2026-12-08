"""마블 예습 8편 "샹치와 텐 링즈의 전설" 긴 영상 (1920x1080 → 업로드용 1280x720, 647.42초, 88컷). 5·6편과 같은 cutengine·규칙.
고정 카메라(줌·팬·흔들림·플래시 없음), 인물 흔들림 없음, 오른쪽 위 '엉뚱한 동화극장' 로고 고정, 변하는 장면은 정지 단계로.
아이용: 맞으면 별·데굴데굴, 피·상처 없음. 슬픈 장면(엄마, 아빠의 마지막)은 조용하게 꽃·눈물·반짝이 가루로만.
어둠의 괴물은 얼굴 없는 동글동글한 그림자(눈만 희미하게).
음성: Release story-marvel-08 녹음 그대로(새 녹음 없음). 비명 사전 검사(scream_scan_08.py) 0건이라 원본을 그대로 쓴다.
그림: node animation/marvel/px_build_08.js animation/marvel/shangchi.px.js  (out/sprites/*.png)
시간: 컷 안 비율(0~1), "@n"(이 컷 n번째 문장 시작), "@n+0.3"(그 문장의 30% 지점).
    python3 animation/marvel/long_08.py --list | --measure | --preview | --frames 12 300 | (없음: 최종 렌더)
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cutengine as E
from cutengine import L3
import long_04, long_05, long_06          # 앞 편 소품(포털·비행기·자동차·꽃·하트 …)과 배경 움직임 설정
from long_05 import S, alt, resolve, G, HY

C, lerp, ease = L3.C, L3.lerp, L3.ease
L3.COL.update({"E": "#1fb58f", "L": "#123a5a", "N": "#0b2240", "P": "#ff6fae", "Z": "#2a2140", "q": "#7fc8a0", "Q": "#4c8c74", "S": "#d39a72", "H": "#3a2414"})
DY = 26                                    # 큰 괴물 y

# ---------------------------------------------------------------- 8편 소품 (그 자리에서만 그림, 화면 플래시 없음)
def ring(d, x, y, r=4, glow=0):
    d.ellipse((x - r, y - r * 0.45, x + r, y + r * 0.45), outline=C("b")); d.ellipse((x - r + 1, y - r * 0.45 + 1, x + r - 1, y + r * 0.45 - 1), outline=C("C" if glow else "c"))
def P_rings8(cv, d, x, y, u, T, glow=1):
    """동굴 속 열 개의 팔찌 (두 줄로 쌓여 반짝)."""
    for j in range(10): ring(d, x + (j % 5) * 9, y - (j // 5) * 5, 4, glow and (int(T * 3) + j) % 4 == 0)
def P_ringorbit(cv, d, x, y, u, T, r=18, n=10):
    """팔찌들이 둘레를 빙글빙글 (텐 링즈의 춤, 과학: 빙글빙글 도는 힘)."""
    for j in range(n):
        a = T * 2.2 + j * 2 * math.pi / n; ring(d, x + math.cos(a) * r, y + math.sin(a) * r * 0.45, 3, j % 3 == 0)
def P_jade8(cv, d, x, y, u, T, n=1, glow=0):
    """엄마의 초록 옥 목걸이 (n=2: 두 개가 하나로 붙음)."""
    for j in range(n):
        cx = x + (j * 9 if n == 2 and u < 0.5 else 0) if n == 2 else x
        d.line((cx - 5, y - 8, cx, y), fill=C("k")); d.line((cx + 5, y - 8, cx, y), fill=C("k")); d.ellipse((cx - 3, y, cx + 3, y + 6), fill=C("E"), outline=C("k")); d.point((cx - 1, y + 2), fill=C("q"))
    if glow and int(T * 4) % 2: d.ellipse((x - 7, y - 3, x + 7 + (9 if n == 2 and u < 0.5 else 0), y + 9), outline=C("q"))
def P_watermap(cv, d, x, y, u, T):
    """물로 된 지도: 단계 3개로 나타남 (산 → 길 → 별표)."""
    st = 0 if u < 0.3 else (1 if u < 0.6 else 2)
    d.rectangle((x, y, x + 60, y + 34), outline=C("c")); d.line((x + 4, y + 28, x + 18, y + 10, x + 30, y + 26, x + 44, y + 8, x + 56, y + 28), fill=C("c"))
    if st >= 1:
        for j in range(8): d.point((x + 6 + j * 6, y + 30 - j * 2 + (j % 2) * 2), fill=C("C"))
    if st >= 2: d.text((x + 46, y + 2), "*", fill=C("f"))
    for j in range(5): d.point((x + (j * 13 + int(T * 9)) % 60, y + 34 + (j % 2)), fill=C("n"))
def P_bamboo8(cv, d, x, y, u, T):
    """저절로 움직여 길을 숨기는 대나무: 단계 3개 (열림 → 반 → 닫힘)."""
    st = 0 if u < 0.33 else (1 if u < 0.66 else 2)
    for j, base in enumerate((-18, -9, 9, 18)):
        bx = x + base * (1 - st * 0.5); d.rectangle((bx, y, bx + 3, y + 56), fill=C("g")); [d.line((bx, yy, bx + 3, yy), fill=C("G")) for yy in range(y + 6, y + 56, 10)]
def P_babies(cv, d, x, y, u, T):
    for j, col in enumerate(("r", "a")):
        bx = x + j * 18; d.ellipse((bx, y + 4, bx + 14, y + 14), fill=C("w"), outline=C("k")); d.ellipse((bx + 3, y, bx + 11, y + 8), fill=C("s"), outline=C("k")); d.rectangle((bx + 3, y, bx + 11, y + 2), fill=C("k"))
        d.point((bx + 5, y + 4), fill=C("k")); d.point((bx + 9, y + 4), fill=C("k")); d.rectangle((bx + 2, y + 10, bx + 12, y + 11), fill=C(col))
def P_notes(cv, d, x, y, u, T):
    for j in range(4):
        nx = x + j * 14; ny = y - ((T * 10 + j * 7) % 20); d.ellipse((nx, ny + 4, nx + 4, ny + 7), fill=C("f")); d.line((nx + 4, ny, nx + 4, ny + 6), fill=C("f"))
def P_wheel(cv, d, x, y, u, T, turn=0):
    d.ellipse((x - 9, y - 9, x + 9, y + 9), outline=C("k"), width=2); a = turn * (0.5 if int(T * 6) % 2 else -0.5)
    d.line((x - math.cos(a) * 8, y - math.sin(a) * 8, x + math.cos(a) * 8, y + math.sin(a) * 8), fill=C("k"), width=2)
def P_gate8(cv, d, x, y, u, T, stage=0):
    """어둠의 문 (bg_gate 의 문 위에): 0 닫힘·봉인, 1 금이 감, 2 열림(안은 그림자 소용돌이)."""
    if stage >= 1: d.line((x + 20, y, x + 26, y + 20, x + 18, y + 40, x + 28, y + 66), fill=C("V"), width=1)
    if stage >= 2:
        d.rectangle((x, y, x + 52, y + 72), fill=C("z"))
        for j in range(4): r = 6 + ((T * 8 + j * 7) % 26); d.ellipse((x + 26 - r, y + 36 - r, x + 26 + r, y + 36 + r), outline=C("U"))
def P_voice(cv, d, x, y, u, T, dx=1):
    """엄마 목소리 흉내: 보라 물결 소리줄 (문에서 밖으로)."""
    for j in range(3):
        xx = x + dx * ((T * 16 + j * 12) % 36); d.arc((xx - 6, y - 8 - j * 3, xx + 6, y + 8 + j * 3), -50 if dx > 0 else 130, 50 if dx > 0 else 230, fill=C("V"))
def P_souls(cv, d, x, y, u, T, n=6):
    """날개 달린 작은 그림자들 (얼굴 없음): 날갯짓은 두 그림 번갈아."""
    for j in range(n):
        sx = x + (j % 4) * 24 + math.sin(T * 1.5 + j) * 4; sy = y + (j // 4) * 16 + ((j * 7) % 9)
        L3.stamp(cv, "sel1" if (int(T * 5) + j) % 2 else "sel2", sx, sy)
def P_bubbles(cv, d, x, y, u, T, n=10):
    for j in range(n):
        bx = x + (j * 17) % 90 + math.sin(T * 2 + j) * 2; by = y - ((T * 12 + j * 9) % 60); d.ellipse((bx, by, bx + 3, by + 3), outline=C("c"))
def P_splash(cv, d, x, y, u, T):
    st = 0 if u < 0.3 else (1 if u < 0.6 else 2)
    for j in range(7):
        a = math.pi * (j + 0.5) / 7; r = 8 + st * 8; d.ellipse((x + math.cos(a) * r * 1.6 - 2, y - math.sin(a) * r - 2, x + math.cos(a) * r * 1.6 + 2, y - math.sin(a) * r + 2), fill=C("c"))
    d.ellipse((x - 18 - st * 6, y - 3, x + 18 + st * 6, y + 3), outline=C("w"))
def P_swirl(cv, d, x, y, u, T, col="c"):
    """물처럼 흐르는 무술: 둘레를 도는 물줄기."""
    for j in range(10):
        a = T * 3 + j * 0.45; r = 12 + j * 0.8; d.point((x + math.cos(a) * r, y + math.sin(a) * r * 0.6), fill=C(col if j % 3 else "C"))
def P_top(cv, d, x, y, u, T, state="spin"):
    """팽이: spin(꼿꼿이 서서 무늬가 돎) / fall(옆으로 누움)."""
    if state == "fall":
        d.polygon([(x - 10, y + 12), (x + 8, y + 6), (x + 12, y + 14), (x - 6, y + 18)], fill=C("r"), outline=C("k")); d.line((x + 12, y + 14, x + 16, y + 16), fill=C("k")); return
    d.polygon([(x - 10, y), (x + 10, y), (x, y + 16)], fill=C("r"), outline=C("k")); d.rectangle((x - 1, y - 5, x + 1, y), fill=C("j"))
    k = int(T * 12) % 3
    for j in range(3): xx = x - 8 + ((j * 6 + k * 2) % 16); d.line((xx, y + 1, xx + 1, y + 5), fill=C("f"))
    d.arc((x - 16, y - 2, x + 16, y + 10), 200, 340, fill=C("w"))
def P_bike8(cv, d, x, y, u, T, state="go"):
    """자전거: go(바퀴 살이 돌고 꼿꼿) / stop(바퀴 멈추고 비스듬히 휘청)."""
    tilt = 6 if state == "stop" else 0
    for wx in (0, 30):
        cx, cy = x + wx, y + 14; d.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), outline=C("k"), width=2)
        a = (T * 9 if state == "go" else 0.4) + wx
        for q in range(3): d.line((cx, cy, cx + math.cos(a + q * 2.1) * 7, cy + math.sin(a + q * 2.1) * 7), fill=C("e"))
    d.line((x, y + 14, x + 14 + tilt, y + 2, x + 30, y + 14), fill=C("r"), width=2); d.line((x + 14 + tilt, y + 2, x + 24 + tilt, y), fill=C("r"), width=2)
    if state == "go": [d.line((x - 14 - j * 4, y + 6 + j * 4, x - 8 - j * 4, y + 6 + j * 4), fill=C("w")) for j in range(3)]
    else: d.text((x + 34, y - 8), "?!", fill=C("f"))
def P_gyro(cv, d, x, y, u, T):
    """자이로스코프: 바깥 고리 두 개 + 가운데 빠르게 도는 원판."""
    d.ellipse((x - 16, y - 16, x + 16, y + 16), outline=C("f")); d.ellipse((x - 16, y - 6, x + 16, y + 6), outline=C("O"))
    w = abs(math.cos(T * 9)) * 12 + 1; d.ellipse((x - w, y - 12, x + w, y + 12), fill=C("e"), outline=C("k")); d.line((x, y - 18, x, y + 18), fill=C("W"))
def P_phone8(cv, d, x, y, u, T, rot=0):
    """스마트폰 (rot 0: 세로, 1: 가로 — 화면 그림도 같이 돈다)."""
    if not rot:
        d.rounded_rectangle((x, y, x + 16, y + 28), 3, fill=C("d"), outline=C("k")); d.rectangle((x + 2, y + 3, x + 14, y + 24), fill=C("n")); d.ellipse((x + 5, y + 8, x + 11, y + 14), fill=C("f"))
    else:
        d.rounded_rectangle((x - 6, y + 6, x + 22, y + 22), 3, fill=C("d"), outline=C("k")); d.rectangle((x - 3, y + 8, x + 18, y + 20), fill=C("n")); d.ellipse((x + 4, y + 11, x + 10, y + 17), fill=C("f"))
def P_ship(cv, d, x, y, u, T):
    d.polygon([(x, y + 8), (x + 34, y + 8), (x + 28, y + 16), (x + 6, y + 16)], fill=C("r"), outline=C("k")); d.rectangle((x + 10, y, x + 22, y + 8), fill=C("w"), outline=C("k"))
    for j in range(4): d.point((x - 4 + ((T * 6 + j * 11) % 44), y + 18), fill=C("c"))
def P_scope(cv, d, x, y, u, T):
    d.rectangle((x, y + 4, x + 22, y + 12), fill=C("W"), outline=C("k")); d.rectangle((x + 4, y, x + 8, y + 16), fill=C("f"), outline=C("k")); d.rectangle((x + 14, y, x + 18, y + 16), fill=C("f"), outline=C("k"))
def P_hits(cv, d, x, y, u, T, n0=0, n1=100):
    d.rectangle((x - 2, y - 2, x + 34, y + 10), fill=C("k")); d.text((x + 2, y), f"x{int(lerp(n0, n1, u))}", fill=C("f"))
def P_car8(cv, d, x, y, u, T, col="b"):
    """주차하는 자동차: 오른쪽에서 들어와 x 에 멈춘다 (멈춘 뒤 열쇠 반짝)."""
    xx = x + (1 - ease(min(1, u * 2))) * 80; d.rectangle((xx, y, xx + 34, y + 9), fill=C(col), outline=C("k")); d.rectangle((xx + 7, y - 6, xx + 25, y), fill=C("c"), outline=C("k"))
    d.ellipse((xx + 4, y + 6, xx + 11, y + 13), fill=C("k")); d.ellipse((xx + 23, y + 6, xx + 30, y + 13), fill=C("k"))
    if u > 0.55 and int(T * 4) % 2: d.point((xx - 3, y - 4), fill=C("f")); d.point((xx - 4, y - 5), fill=C("w"))
def P_tape(cv, d, x, y, u, T, w=30): d.rectangle((x, y, x + w, y + 3), fill=C("f")); [d.point((x + j, y + 1), fill=C("k")) for j in range(0, w, 4)]
for _n, _f in list(globals().items()):
    if _n.startswith("P_"): L3.PROPS[_n[2:]] = _f

# 배경 움직임: 앞 편 종류 + 물속(거품이 올라감)
L3.AMB.update({"bg_mountain": "dust", "bg_ancient": "day", "bg_bamboo": "day", "bg_home": "day", "bg_dojo": "dust", "bg_sf": "day", "bg_karaoke": "party", "bg_bus": "none",
               "bg_hill": "day", "bg_macau": "stars", "bg_scaffold": "stars", "bg_tenrings": "dust", "bg_hall8": "dust", "bg_cell": "dust", "bg_talo": "day", "bg_gate": "stars",
               "bg_lake": "day", "bg_water": "water", "bg_battle": "stars", "bg_talo_peace": "day", "bg_sfnight": "stars", "bg_gyro": "stars"})
_amb = L3.ambient
def ambient8(cv, d, bg, T):
    kind = L3.AMB.get(bg, "dust")
    if kind == "water":
        for j in range(18): x = (j * 37 + math.sin(T + j) * 3) % 192; y = 100 - ((T * (8 + j % 5) + j * 13) % 100); d.ellipse((x, y, x + 2, y + 2), outline=C("n"))
    elif kind == "party":
        for j in range(8): d.ellipse((10 + j * 24, 4, 14 + j * 24, 8), fill=C("a" if (int(T * 2) + j) % 2 else "V"))
    elif kind == "none":                     # 버스 안: 창밖 건물이 지나감 (버스가 달리는 느낌)
        for w in range(5):
            x0 = 8 + w * 46
            for j in range(3):
                bx = x0 + ((j * 15 - T * 40) % 45) - 6; h = 6 + (j * 5 + w) % 9
                xa, xb = max(x0, bx), min(x0 + 33, bx + 8)
                if xb > xa: d.rectangle((xa, 40 - h, xb, 39), fill=C("W" if (j + w) % 2 else "I"))
    else: _amb(cv, d, bg, T)
L3.ambient = ambient8
_fx = L3.fx
def fx8(cv, d, T, k, e, a, b):
    """글자 효과에 1px 검은 테두리를 둘러 밝은 배경에서도 읽히게 (8편)."""
    if e[0] == "text" and e[1] <= k < e[2]:
        for ox, oy in ((-1, 0), (1, 0), (0, -1), (0, 1)): d.text((e[3] + ox, e[4] + oy), e[5], fill=C("k"))
    _fx(cv, d, T, k, e, a, b)
L3.fx = fx8

# ---------------------------------------------------------------- 컷 (88)
SPECS = [
 # ---- 1장면 인트로
 S("bg_title", [[(0, -50, G, "walk:shc"), (0.4, 60, G, "walk:shc"), (0.42, 60, G, "shc_u"), ("@1", 60, G, None)], [("@1", 60, G, "shr_glow")]],
   [("prop", "@1", 1, "ringorbit", 84, 66, 22), ("text", "@1", 1, 110, 14, "SHANG-CHI", "f"), ("tw", 0.45, 90, 36)], [(0.42, "pop"), ("@1", "power")]),
 S("bg_title", [[("@1", 0, G, "irn_s")], [("@1+0.3", 56, G, "thr_s")], [("@1+0.6", 112, G, "spd_s")]],
   [("bubble", 0.05, "@1", 60, 20, "NEW HERO!"), ("text", "@1+0.15", 1, 24, 30, "X", "r"), ("text", "@1+0.45", 1, 80, 30, "X", "r"), ("text", "@1+0.75", 1, 136, 30, "X", "r")],
   [(0.05, "ting"), ("@1+0.15", "pop"), ("@1+0.45", "pop"), ("@1+0.75", "pop")]),
 S("bg_dojo", [[(0, 50, G, "shc_flow")] + alt(50, G, ["shc_flow", "shc_flow2", "shc_kick", "shc_block"], 0.1, 1, 8)], [("prop", 0.1, 1, "swirl", 80, 70), ("text", 0.4, 1, 20, 14, "SOFT & FAST", "c")], [(0.1, "pop"), (0.55, "pop")]),
 S("bg_tenrings", [[(0, 10, G, "shc_s")], [(0.3, 120, G, "wen_s!"), ("@1", 120, G, "wen_glow!")]], [("text", 0.3, "@1", 100, 14, "DAD...", "r"), ("prop", "@1", 1, "ringorbit", 144, 70, 20), ("bubble", "@1+0.4", 1, 4, 20, "LET'S GO!")],
   [(0.3, "bonk"), ("@1", "power")]),
 # ---- 2장면 천 년 전
 S("bg_mountain", [[(0, -40, G, "walk:wen0"), ("@1", 60, G, "walk:wen0"), ("@1+0.1", 60, G, "wen0_u")]], [("text", 0, "@1", 50, 14, "1000 YEARS AGO", "f"), ("prop", 0, 1, "rings8", 92, 86, 1), ("glow", "@1", 1, 110, 84, 4, 16, "c")],
   [(0.05, "ting"), ("@1+0.1", "power")]),
 S("bg_mountain", [[(0, 30, G, "wna_s"), (0.2, 30, G, "wna_u")]], [("text", 0.05, "@1", 70, 14, "TEN RINGS", "c"), ("proj", "@1", "@1+0.6", 50, 40, 160, 76, "ring1", 10), ("pow", "@1+0.6", 164, 78, "c"), ("prop", "@1+0.6", 1, "puff", 160, 70)],
   [(0.2, "power"), ("@1", "pew"), ("@1+0.6", "bonk")]),
 S("bg_ancient", [[(0, 30, G, "wna_s"), ("@1", 30, G, "walk:wna"), (1, 90, G, "walk:wna")]], [("prop", 0, "@1", "clock", 120, 30), ("text", 0.05, "@1", 100, 60, "NO AGING", "f"), ("text", "@1", 1, 120, 14, "MINE!", "r")],
   [(0.05, "ting"), ("@1", "pop")]),
 S("bg_ancient", [[(0, 70, G, "wna_s")]], [("text", 0, 1, 50, 14, "1000 YEARS", "f"), ("prop", 0, 1, "count", 120, 40, 0, 1000), ("prop", 0.2, 1, "rings8", 120, 92, 1)], [(0.05, "ting")]),
 S("bg_ancient", [[(0, 70, G, "wna_t~")] + alt(70, G, ["wna_t~", "wna_u", "wna_t~"], 0.15, 1, 6)], [("glow", 0, 1, 104, 60, 4, 14, "c"), ("text", "@1", 1, 10, 14, "ALL MINE", "r")], [(0.05, "power"), ("@1", "clang")]),
 # ---- 3장면 타로와 잉리
 S("bg_bamboo", [[(0, -50, G, "walk:wna"), (0.7, 40, G, "walk:wna"), (0.72, 40, G, "wna_s")]], [("text", "@1", 1, 110, 14, "TA LO?", "f")], [("@1", "ting")]),
 S("bg_bamboo", [[(0, 4, G, "wna_s")]], [("prop", 0, 1, "bamboo8", 96, 40), ("text", "@1", 1, 120, 14, "SECRET PATH", "f")], [(0.33, "pop"), (0.66, "pop")]),
 S("bg_bamboo", [[(0, 20, G, "wna_s")], [(0.1, 220, G, "walk:yin!"), (0.45, 110, G, "walk:yin!"), (0.47, 110, G, "yin_s!")]], [("text", "@1", 1, 100, 14, "YING LI", "c"), ("prop", "@1", 1, "swirl", 134, 70)],
   [(0.47, "pop"), ("@1", "ting")]),
 S("bg_bamboo", [alt(30, G, ["wna_punch", "wna_s"], 0, 1, 6), alt(100, G, ["yin_flow!", "yin_flow2!"], 0, 1, 6)], [("prop", 0, 1, "swirl", 124, 70), ("text", 0.3, 1, 80, 14, "LIKE WATER", "c")],
   [(1 / 6, "clang"), (3 / 6, "clang"), (5 / 6, "clang")]),
 S("bg_bamboo", [[(0, 30, G, "wna_punch"), ("@1", 30, G, "wna_s"), ("@2", 30, G, "wna_t")], [(0, 100, G, "yin_flow2!"), ("@1", 100, G, "yin_s!"), ("@2", 100, G, "yin_love!")]],
   [("prop", 0, "@1", "swirl", 124, 70), ("stars", "@1", "@2", 50, 30), ("text", "@1", "@2", 20, 14, "LOST!", "f"), ("prop", "@2", 1, "heart2", 90, 30), ("prop", "@2+0.4", 1, "heart2", 100, 20)],
   [(0.15, "clang"), ("@1", "boing"), ("@2", "ting")]),
 # ---- 4장면 가족, 슬픔, 훈련, 떠남
 S("bg_home", [[(0, 30, G, "wen_s"), ("@0+0.5", 30, G, "wen0_s"), ("@1", 30, G, "wen0_love")], [("@1", 100, G, "yin_love!")]], [("prop", "@0+0.5", 1, "rings8", 10, 92, 0), ("text", "@0+0.5", "@1", 60, 14, "RINGS OFF", "c"), ("prop", "@1", 1, "heart2", 96, 26)],
   [("@0+0.5", "clang"), ("@1", "ting")]),
 S("bg_home", [[(0, 20, G, "wen0_love")], [(0, 110, G, "yin_love!")]], [("prop", 0.1, 1, "babies", 80, 76), ("text", 0.15, "@1", 20, 14, "SHANG-CHI & XIALING", "f"), ("prop", "@1", 1, "heart2", 70, 24), ("prop", "@1+0.3", 1, "heart2", 100, 18)],
   [(0.1, "pop"), ("@1", "ting")]),
 S("bg_home", [[(0, 30, G, "wen0_s"), ("@1", 30, G, "wen0_sad") if False else ("@1", 30, G, "wen0_s")], [(0, 100, G, "yin_s!"), ("@1", 100, G, "dust1:yin_s!"), ("@1+0.4", 100, G, "dust2:yin_s!"), ("@1+0.75", 100, G, "dust3:yin_s!")]],
   [("prop", "@1+0.75", 1, "flowers", 100, 90, 3), ("prop", "@1+0.5", 1, "tear", 44, 52)], [("@1", "ting")]),
 S("bg_tenrings", [[(0, 70, G, "wen0_s"), ("@0+0.5", 70, G, "wen_s"), ("@1", 70, G, "wen_glow")]], [("prop", 0, "@0+0.5", "rings8", 66, 92, 0), ("text", "@1", 1, 20, 14, "FROZEN HEART", "c"), ("prop", "@1", 1, "ringorbit", 94, 70, 18)],
   [("@0+0.5", "clang"), ("@1", "power")]),
 S("bg_dojo", [[(0, 120, G, "wen_s!")] + alt(120, G, ["wen_s!", "wen_t!~"], 0.2, 1, 4), alt(30, G, ["shk_hit", "shk_s"], 0, 1, 8)], [("text", 0, 1, 20, 14, "TRAIN!", "r"), ("pow", 1 / 8, 80, 66, "f"), ("pow", 5 / 8, 80, 66, "f")],
   [(1 / 8, "bonk"), (5 / 8, "bonk")]),
 S("bg_dojo", [alt(96, G, ["shk_hit", "shk_s"], 0, 1, 10)], [("prop", 0, 1, "hits", 40, 30, 0, 100), ("pow", 0.1, 140, 66, "W"), ("pow", 0.5, 140, 66, "W"), ("pow", 0.9, 140, 66, "W")],
   [(0.1, "bonk"), (0.3, "bonk"), (0.5, "bonk"), (0.7, "bonk"), (0.9, "bonk")]),
 S("bg_night", [[(0, 80, G, "shk_tired"), ("@0+0.6", 80, G, "shk_bag!"), (0.85, -60, G, "shk_bag!")]], [("text", 0, "@0+0.6", 20, 14, "AGE 14", "f"), ("bubble", 0.15, "@0+0.6", 110, 20, "NO MORE"), ("prop", "@1", 1, "plane", 120, 20)],
   [(0.15, "pop"), ("@1", "power")]),
 # ---- 5장면 샌프란시스코
 S("bg_sf", [[(0, 200, G, "walk:shn!"), (0.5, 100, G, "walk:shn!"), (0.52, 100, G, "shn_s!")]], [("text", 0, 1, 60, 14, "SAN FRANCISCO", "f"), ("bubble", "@1", 1, 110, 26, "I'M SHAUN")], [(0.05, "ting"), ("@1", "pop")]),
 S("bg_sf", [[(0, 96, G, "shn_t")]], [("prop", 0, 0.5, "car8", 150, 82, "b"), ("prop", 0.5, 1, "car8", 150, 82, "y"), ("text", 0.1, 1, 60, 14, "VALET", "f")], [(0.5, "pop")]),
 S("bg_sf", [[(0, 50, G, "shn_s"), ("@1", 50, G, "shn_u")], [(0, 220, G, "walk:kat!"), (0.4, 110, G, "walk:kat!"), (0.42, 110, G, "kat_s!"), ("@1", 110, G, "kat_wow!")]],
   [("text", 0.42, "@1", 110, 14, "KATY", "q"), ("prop", "@1", 1, "heart2", 96, 26)], [(0.42, "pop"), ("@1", "ting")]),
 S("bg_karaoke", [alt(30, G, ["shn_mic", "shn_wow"], 0, "@1", 4) + [("@1", 30, G, "shn_s")], alt(110, G, ["kat_mic!", "kat_wow!"], 0, "@1", 4) + [("@1", 110, G, "kat_s!")]],
   [("prop", 0, "@1", "notes", 70, 40), ("bubble", "@1+0.3", 1, 100, 20, "KUNG FU? NO!")], [(0.05, "ting"), ("@1", "pop")]),
 # ---- 6장면 버스 싸움
 S("bg_bus", [[(0, 20, G, "shn_s")], [(0, 66, G, "kat_s")], [("@1", 220, G, "walk:tns!"), (1, 130, G, "walk:tns!")]], [("text", "@1", 1, 120, 14, "BIG GUYS", "r")], [("@1", "bonk")]),
 S("bg_bus", [[(0, 10, G, "shn_s")], [(0, 56, G, "kat_shock")], [(0, 120, G, "raz_s!")]], [("tw", 0.3, 128, 72), ("text", 0.4, 1, 110, 14, "BLADE ARM", "W")], [(0.3, "clang")]),
 S("bg_bus", [[(0, 20, G, "shn_s"), ("@2", 20, G, "walk:shn"), ("@2+0.25", 60, G, "shn_punch")], [(0, 110, G, "raz_t!~"), ("@2+0.3", 120, G, "raz_dizzy!")]],
   [("bubble", 0.05, "@1", 90, 20, "NECKLACE!"), ("prop", "@1", "@2", "jade8", 70, 40, 1, 1), ("pow", "@2+0.3", 100, 64, "f"), ("stars", "@2+0.4", 1, 140, 28)], [("@1", "ting"), ("@2+0.3", "bonk")]),
 S("bg_bus", [[(0, 0, G, "shn_spin"), (0.3, 60, 30, "shn_kick"), (0.6, 110, G, "shn_punch")], [(0, 150, G, "tns_s!"), (0.35, 150, G, "tns_dizzy!"), (0.7, 140, G, "lie:tns_dizzy")]],
   [("pow", 0.33, 140, 60, "W"), ("stars", 0.4, 1, 166, 34), ("text", 0.6, 1, 20, 14, "WHOOSH", "f")], [(0.33, "bonk"), (0.65, "boing")]),
 S("bg_bus", [[(0, 40, G, "shn_kick"), ("@1", 40, G, "shn_block")], [(0, 120, G, "tns_dizzy!"), (0.3, 130, 60, "tum:tns_dizzy"), ("@1", 130, 60, None)]],
   [("pow", 0.25, 110, 60, "f"), ("text", "@1", 1, 60, 14, "NO BRAKES!", "r"), ("bubble", "@1+0.3", 1, 110, 30, "!?")], [(0.25, "bonk"), ("@1", "clang")]),
 S("bg_bus", [[(0, 20, G, "kat_drive")], [(0, 110, G, "shn_s!")], [("@1", 20, G, None)]] if False else
   [[(0, 20, G, "kat_drive"), ("@1", 20, G, "kat_shock")], [(0, 110, G, "shn_s!")]], [("prop", 0, "@1", "wheel", 66, 66, 1), ("text", 0.25, "@1", 70, 14, "STOP!", "f"), ("bubble", "@2", 1, 30, 20, "WHO ARE YOU?")],
   [(0.25, "clang"), ("@2", "pop")]),
 # ---- 7장면 진짜 이름, 마카오, 샤링
 S("bg_sfnight", [[(0, 20, G, "shn_t~")] + alt(20, G, ["shn_t~", "shn_s"], 0.1, 1, 4), [(0, 110, G, "kat_s!"), ("@1", 110, G, "kat_shock!")]], [("text", "@1", 1, 30, 14, "MY NAME: SHANG-CHI", "f")], [("@1", "ting")]),
 S("bg_sfnight", [[(0, 20, G, "shn_t~")] + alt(20, G, ["shn_t~", "shn_s"], 0.1, "@1", 3), [(0, 110, G, "kat_shock!")]], [("prop", 0.05, "@1", "rings8", 70, 30, 1), ("text", 0.05, "@1", 64, 10, "DAD = RINGS", "c"), ("prop", "@1", 1, "jade8", 92, 30, 1, 1)],
   [(0.05, "power"), ("@1", "ting")]),
 S("bg_sfnight", [[(0, 30, G, "shn_s"), ("@1", 30, G, "shn_u")], [(0, 100, G, "kat_s!"), ("@1", 100, G, "kat_u!")]], [("prop", 0, "@1", "jade8", 80, 30, 2), ("text", 0, "@1", 70, 14, "SISTER!", "f"), ("prop", "@1", 1, "plane", 120, 14), ("text", "@1+0.3", 1, 20, 14, "MACAU", "f")],
   [(0.05, "ting"), ("@1", "power")]),
 S("bg_macau", [[(0, 70, G, "xia_s")] + alt(70, G, ["xia_s", "xia_u"], 0.3, 1, 4)], [("text", 0.1, 1, 60, 10, "XIALING", "r"), ("text", 0.3, 1, 130, 14, "FIGHT CLUB", "f")], [(0.1, "pop")]),
 S("bg_macau", [[(0, 20, G, "shn_s"), ("@1+0.3", 30, 60, "tum:shn_s"), ("@1+0.7", 30, G, "shn_s")], [(0, 110, G, "xia_mad!"), ("@1", 100, G, "xia_kick!"), ("@1+0.6", 110, G, "xia_mad!")]],
   [("bubble", 0.1, "@1", 100, 22, "YOU LEFT ME!"), ("pow", "@1+0.3", 60, 60, "W"), ("stars", "@1+0.7", 1, 50, 30)], [(0.1, "pop"), ("@1+0.3", "bonk")]),
 S("bg_scaffold", [[(0, -4, 12, "shn_block"), ("@1", -4, 12, "shn_kick")], [(0.1, 54, 12, "tns_punch!"), ("@1+0.3", 54, 12, "tns_dizzy!")], [(0, 96, G, "xia_dart!")], [(0, 136, G, "kat_shock!")]],
   [("pow", "@1+0.3", 50, 34, "f"), ("text", 0, "@1", 20, 100 - 70, "WOBBLY!", "f"), ("stars", "@1+0.4", 1, 74, 26)], [(0.1, "clang"), ("@1+0.3", "bonk")]),
 S("bg_macau", [[(0, -6, G, "kat_shock")], [(0, 34, G, "shn_s")], [(0, 74, G, "xia_s")], [(0.15, 220, G, "walk:wen!"), (0.5, 130, G, "walk:wen!"), (0.52, 130, G, "wen_glow!")]],
   [("prop", 0.55, 1, "ringorbit", 64, 70, 40), ("text", 0.55, 1, 20, 14, "CAUGHT", "r")], [(0.52, "power")]),
 # ---- 8장면 아빠의 집, 목걸이, 물 지도
 S("bg_hall8", [[(0, 130, G, "wen_t!~")] + alt(130, G, ["wen_t!~", "wen_s!"], 0.1, 1, 4), [(0, 10, G, "shn_s")], [(0, 56, G, "xia_s")]], [("bubble", "@1", 1, 10, 20, "MOM? ALIVE?")], [("@1", "pop")]),
 S("bg_hall8", [[(0, 130, G, "wen_t!~"), ("@2", 130, G, "wen_glow!")], [(0, 10, G, "shn_s")]], [("prop", 0.05, 1, "voice", 80, 40, 1), ("text", 0.05, "@1", 60, 14, "THE DOOR", "V"), ("text", "@2", 1, 60, 14, "BREAK IT!", "r")],
   [(0.05, "ting"), ("@2", "power")]),
 S("bg_hall8", [[(0, 130, G, "wen_s!")], [(0, 10, G, "shn_s")]], [("prop", 0, "@1", "jade8", 90, 40, 1), ("prop", "@1", 1, "jade8", 86, 40, 2, 1)], [(0.05, "ting"), ("@1+0.5", "power")]),
 S("bg_hall8", [[(0, 130, G, "wen_s!"), ("@1", 130, G, "wen_soft!~")], [(0, 10, G, "shn_s")]], [("prop", 0, 1, "watermap", 66, 30), ("text", "@2", 1, 60, 14, "COME, SON", "f")], [(0.05, "power"), ("@2", "ting")]),
 S("bg_hall8", [[(0, 130, G, "wen_soft!~"), ("@1", 130, G, "wen_s!")], [(0, 10, G, "shn_s"), ("@1", 10, G, "shn_sad")]], [("bubble", "@1+0.3", 1, 50, 22, "REALLY MOM?"), ("prop", "@2", 1, "voice", 80, 50, -1)], [("@1", "pop")]),
 # ---- 9장면 감옥, 트레버, 모리스
 S("bg_cell", [[(0, 0, G, "shn_s")], [(0, 40, G, "xia_s")], [(0, 80, G, "kat_s")], [("@1", 136, G, "trv_s!"), ("@2", 136, G, "trv_wave!")]], [("prop", 0, "@1", "bars", 120, 20, 0), ("text", "@2", 1, 120, 14, "TREVOR", "x")],
   [(0.05, "clang"), ("@1", "pop"), ("@2", "ting")]),
 S("bg_cell", [[(0, 30, G, "shn_s")], [(0, 110, G, "trv_t!~"), ("@0+0.5", 110, G, "trv_wave!")]], [("text", 0.05, "@1", 70, 14, "ACTOR", "f"), ("prop", "@0+0.5", "@1", "label", 110, 30, "FAKE DAD", "r"), ("bubble", "@1", 1, 30, 20, "CUTE!")],
   [(0.05, "pop"), ("@1", "ting")]),
 S("bg_cell", [[(0, 80, 66, "mor_s"), (0.3, 80, 60, "mor_f"), (0.5, 80, 66, "mor_s"), (0.75, 80, 60, "mor_f")], [(0, 10, G, "kat_wow")]], [("text", "@1", 1, 60, 14, "MORRIS!", "O"), ("prop", "@1", 1, "heart2", 112, 50)],
   [("@1", "ting")]),
 S("bg_cell", [[(0, 60, 40, "mor_f"), (0.5, 90, 46, "mor_f")], [(0, 120, G, "trv_s!"), ("@1", 120, G, "trv_t!~")]], [("prop", 0, "@1", "watermap", 10, 30), ("text", "@1", 1, 20, 14, "THIS IS MORRIS", "x")], [(0.05, "pop")]),
 S("bg_cell", [[(0, 80, 40, "mor_s"), (0.5, 80, 34, "mor_f")], [(0, 120, G, "trv_t!~")] + alt(120, G, ["trv_t!~", "trv_wave!"], "@1", 1, 3), [(0, 0, G, "shn_s")]], [("bubble", "@1", 1, 30, 20, "FOLLOW ME!")],
   [("@1", "pop")]),
 # ---- 10장면 타로 마을
 S("bg_bamboo", [[(0, 140, 40, "mor_f"), (1, 170, 40, "mor_f")], [(0, -40, G, "walk:shn"), (1, 100, G, "walk:shn")], [(0, -80, G, "walk:xia"), (1, 56, G, "walk:xia")], [(0, -130, G, "walk:kat"), (1, 10, G, "walk:kat")]],
   [("prop", 0.3, 1, "bamboo8", 160, 40), ("text", "@1", 1, 60, 14, "TA LO!", "g")], [(0.05, "pop"), ("@1", "ting")]),
 S("bg_talo", [[(0, 20, G, "shn_u")]], [("text", 0.05, "@1", 70, 14, "BEAUTIFUL", "P"), ("prop", "@1", 1, "flowers", 60, 92, 5)], [(0.05, "ting")]) if False else
 S("bg_talo", [[(0, 0, G, "shn_u")], [("@1", 72, 70, "lion")], [("@1+0.5", 130, 72, "fox9")]], [("text", 0.05, "@1", 70, 14, "BEAUTIFUL", "P")], [(0.05, "ting"), ("@1", "pop"), ("@1+0.5", "pop")]),
 S("bg_talo", [[(0, 0, G, "shn_s")], [(0.45, 230, G, "walk:ynn!"), (0.72, 120, G, "walk:ynn!"), (0.74, 120, G, "ynn_s!")]], [("glow", 0, "@1", 110, 60, 4, 18, "c"), ("text", 0, "@1", 90, 14, "DRAGON?", "c")],
   [(0.05, "power"), ("@1", "pop")]),
 S("bg_talo", [[(0, 20, G, "shn_s")], [(0, 120, G, "ynn_t!~")] + alt(120, G, ["ynn_t!~", "ynn_s!"], 0.1, 1, 4)], [("text", 0.05, "@1", 60, 14, "AUNT NAN", "W"), ("prop", 0.1, 1, "heart2", 96, 30)], [(0.1, "ting")]),
 # ---- 11장면 문 뒤의 진실
 S("bg_gate", [], [("prop", 0, 1, "gate8", 70, 24, 0), ("text", 0.05, "@1", 20, 14, "NOT MOM", "V"), ("text", "@1", 1, 20, 14, "LONG AGO...", "W")], [(0.05, "pop")]),
 S("bg_gate", [[(0, 50, DY, "dwl_dim")]], [("prop", 0, 1, "zz", 130, 30), ("text", 0.1, 1, 10, 14, "SOUL EATER", "V")], [(0.1, "boing")]),
 S("bg_gate", [[(0, 20, DY, "dwl_dim")], [("@1", 130, G, "wen_s!")]], [("prop", 0, 1, "voice", 100, 50, 1), ("bubble", 0.1, "@1", 110, 20, "...DEAR..."), ("text", "@1", 1, 120, 14, "TRICK!", "r")], [("@1", "bonk")]),
 S("bg_gate", [], [("prop", 0, 1, "gate8", 70, 24, 1), ("prop", 0.3, 1, "souls", 10, 20, 8), ("text", 0.1, 1, 110, 14, "DANGER", "r")], [(0.3, "boing")]),
 # ---- 12장면 엄마의 무술 배우기
 S("bg_talo", [[(0, 110, G, "ynn_flow!")], [(0, 10, G, "shc_s"), ("@1", 10, G, "shc_punch"), ("@2", 10, G, "shc_flow")]], [("pow", "@1+0.2", 60, 66, "W"), ("text", "@1", "@2", 50, 14, "POWER", "r"), ("text", "@2", 1, 50, 14, "WATER", "c"), ("prop", "@2", 1, "swirl", 40, 70)],
   [(0.05, "pop"), ("@1+0.2", "bonk"), ("@2", "ting")]),
 S("bg_talo", [[(0, 10, G, "xia_s"), (0.1, 10, G, "xia_dart")], [("@1", 110, G, "kat_s"), ("@1+0.3", 110, G, "kat_bow")]], [("prop", 0.1, "@1", "webline", 60, 66, 100, 60), ("text", 0.1, "@1", 100, 14, "ROPE DART", "r"), ("text", "@1+0.3", 1, 100, 14, "BOW", "q")],
   [(0.1, "pew"), ("@1+0.3", "pop")]),
 S("bg_talo", [[(0, 60, G, "kat_bow"), (0.3, 60, G, "kat_oops")]], [("proj", 0.3, 0.8, 104, 64, 150, 4, "arrow1", 20), ("bubble", 0.6, 1, 10, 20, "OOPS!"), ("text", 0.6, 1, 120, 30, "MISS", "W")], [(0.3, "pew"), (0.6, "boing")]),
 # ---- 13장면 아빠와 아들
 S("bg_lake", [[(0, 220, G, "walk:wen!"), (0.45, 120, G, "walk:wen!"), (0.47, 120, G, "wen_s!")], [(0, 220, G, None), (0.15, 230, G, "walk:tns!"), (0.6, 160, G, "walk:tns!"), (0.62, 160, G, "tns_s!")], [("@1", 20, G, "shc_block")]],
   [("text", 0.05, "@1", 20, 14, "ARMY!", "r"), ("text", "@1", 1, 20, 14, "STOP, DAD", "f")], [(0.47, "power"), ("@1", "clang")]),
 S("bg_lake", [[(0, 20, G, "shc_t~")] + alt(20, G, ["shc_t~", "shc_block"], 0.1, 1, 6), [(0, 120, G, "wen_s!")]], [("prop", 0.1, 1, "voice", 140, 40, 1), ("bubble", "@1", 1, 50, 20, "NOT MOM!")], [(0.05, "pop"), ("@1", "pop")]),
 S("bg_lake", [[(0, 10, G, "shc_block"), ("@2", 10, G, "shc_flow")], [(0, 120, G, "wen_s!"), ("@1", 120, G, "wen_punch!")]],
   [("proj", "@1", "@1+0.5", 120, 60, 40, 60, "ring1", 10), ("proj", "@2", "@2+0.5", 120, 60, 60, 10, "ring1", 0), ("pow", "@1+0.5", 50, 60, "c"), ("text", "@1", 1, 70, 14, "FIGHT", "r")],
   [("@1", "pew"), ("@1+0.5", "clang"), ("@2", "pew")]),
 S("bg_lake", alt(30, G, ["shc_flow", "shc_flow2"], 0, "@1", 6) + [] if False else [alt(30, G, ["shc_flow", "shc_flow2"], 0, "@1", 6) + [("@1+0.3", 30, G, None)], [(0, 120, G, "wen_punch!"), ("@1+0.3", 120, G, None)]],
   [("proj", 0.05, 0.35, 120, 50, 0, 20, "ring1", 10), ("proj", 0.3, 0.6, 120, 70, 0, 80, "ring1", 0), ("prop", "@1+0.3", 1, "splash", 96, 70), ("text", "@1+0.4", 1, 70, 14, "SPLASH!", "c")],
   [(0.05, "pew"), (0.3, "pew"), ("@1+0.3", "boing")]),
 # ---- 14장면 용, 문, 괴물, 아빠의 마지막
 S("bg_water", [[(0.2, 10, 40, "drg_w"), ("@1", 10, 40, "drg_s")], [(0, 136, 6, "shc_s")]], [("prop", 0, 1, "bubbles", 50, 100), ("text", "@1", 1, 60, 4, "WATER DRAGON", "c")], [(0.2, "power"), ("@1", "ting")]),
 S("bg_lake", [[(0, 30, 60, "drg_s"), (0.6, 30, 30, "drg_up")], [(0, 108, 50, "shc_u"), (0.6, 108, 20, "shc_u")]], [("prop", 0, 0.5, "splash", 110, 86), ("text", 0.6, 1, 10, 14, "UP!", "f")], [(0.05, "boing"), (0.6, "power")]),
 S("bg_gate", [[(0, 130, G, "wen_punch!"), ("@1", 130, G, "wen_s!")]], [("prop", 0, "@0+0.3", "gate8", 70, 24, 1), ("prop", "@0+0.3", 1, "gate8", 70, 24, 2), ("pow", "@0+0.3", 96, 60, "V"), ("prop", "@1", 1, "souls", 6, 16, 8)],
   [("@0+0.3", "bonk"), ("@1", "boing")]),
 S("bg_battle", [[(0, 70, DY, "dwl_s"), ("@0+0.3", 70, DY, "dwl_open")], [("@1", 10, G, "wen_sad")]], [("text", "@1", 1, 10, 14, "I WAS TRICKED", "W"), ("prop", "@2", 1, "tear", 42, 52)], [(0.05, "boing")]),
 S("bg_battle", [[(0, 90, DY, "dwl_open")], [(0, 0, G, "shc_s")], [(0.1, 40, G, "wen_block"), (0.3, 40, G, "wen_glow")]], [("prop", 0.3, 1, "ringorbit", 70, 70, 16), ("text", 0.4, 1, 10, 14, "PROTECT SON", "c")], [(0.3, "power")]),
 S("bg_lake", [[(0, 20, G, "shc_s"), ("@1", 20, G, "shr_s")], [(0, 110, G, "wen_soft!"), ("@0+0.5", 110, G, "wen0_s!"), ("@1", 110, G, "dust1:wen0_s!"), ("@1+0.5", 110, G, "dust2:wen0_s!"), ("@2", 110, G, "dust3:wen0_s!")]],
   [("proj", 0.05, "@0+0.5", 120, 66, 50, 66, "ring1g", 6), ("prop", "@2", 1, "heart2", 110, 40), ("prop", "@2", 1, "flowers", 100, 92, 3)], [("@0+0.5", "ting"), ("@2", "ting")]),
 # ---- 15장면 함께 물리치다
 S("bg_battle", [[(0, 70, G, "shr_s"), ("@1", 70, G, "shr_flow")]], [("text", 0.05, "@1", 10, 14, "RINGS + WATER", "c"), ("prop", "@1", 1, "swirl", 96, 70)], [(0.05, "power"), ("@1", "ting")]),
 S("bg_battle", [[(0, 70, G, "shr_glow")], [("@1", 0, G, "xia_dart")], [("@1+0.2", 136, G, "kat_bow!")], [("@1+0.1", 40, -24, "drg_s")]], [("prop", 0, 1, "ringorbit", 94, 70, 24), ("prop", "@1+0.4", 1, "souls", 50, 6, 3), ("text", "@1", 1, 60, 4, "TEAM!", "f")],
   [(0.05, "power"), ("@1", "pop"), ("@1+0.2", "pop")]),
 S("bg_battle", [[(0, 0, G, "kat_bow"), (0.15, 0, G, "kat_shoot")], [(0, 90, DY, "dwl_open")]], [("proj", 0.15, 0.55, 44, 66, 120, 50, "arrow1", 6), ("pow", 0.55, 124, 50, "f"), ("text", 0.6, 1, 10, 14, "BULLSEYE!", "f")], [(0.15, "pew"), (0.55, "bonk")]),
 S("bg_battle", [[(0, 0, G, "shr_punch")], [(0, 90, DY, "dwl_open"), (0.2, 90, DY, "dust1:dwl_open"), (0.4, 90, DY, "dust2:dwl_open"), ("@0+0.9", 90, DY, "dust3:dwl_open")]],
   [("proj", 0.05, 0.2, 40, 60, 120, 50, "ring1g", 0), ("glow", 0.2, "@1", 120, 50, 4, 20, "c"), ("text", "@1", 1, 60, 14, "PEACE", "g"), ("prop", "@1", 1, "flowers", 100, 92, 5)],
   [(0.2, "power"), ("@1", "ting")]),
 # ---- 16장면 다시 샌프란시스코, 웡
 S("bg_karaoke", [[(0, 30, G, "shr_s")], [(0, 100, G, "kat_s!"), ("@1", 100, G, "kat_shock!")]], [("text", 0.05, "@1", 60, 14, "BACK HOME", "f"), ("bubble", "@1", 1, 120, 26, "!?")], [(0.05, "ting"), ("@1", "pop")]),
 S("bg_karaoke", [[(0, 20, G, "shr_s")], [("@1", 120, G, "wng_s!")]], [("prop", 0, 1, "portals", 140, 60, 1), ("text", "@1", 1, 80, 14, "WONG", "o")], [(0.05, "power"), ("@1", "pop")]),
 S("bg_karaoke", [[(0, 20, G, "shr_s")], [(0, 120, G, "wng_t!~")] + alt(120, G, ["wng_t!~", "wng_s!"], 0.1, 1, 5)], [("prop", "@1", 1, "rings8", 40, 30, 1), ("prop", "@2", 1, "waves", 70, 20), ("text", "@2", 1, 90, 14, "SIGNAL?", "c")],
   [("@1", "ting"), ("@2", "power")]),
 S("bg_karaoke", [[(0, 20, G, "shr_s"), ("@1", 20, G, "shr_u")], [(0, 120, G, "wng_t!~"), ("@1", 120, G, "wng_u!")]], [("text", 0.05, "@1", 60, 14, "WELCOME!", "f"), ("text", "@1", 1, 50, 14, "MARVEL HERO", "f"), ("tw", "@1", 40, 30), ("tw", "@1+0.4", 120, 30)],
   [(0.05, "ting"), ("@1", "power")]),
 # ---- 17장면 과학 한 스푼: 빙글빙글 도는 힘
 S("bg_gyro", [[(0, 20, G, "shr_s"), ("@1", 20, G, "shr_glow")]], [("text", 0, 1, 74, 13, "SCIENCE", "f"), ("prop", "@1", 1, "ringorbit", 120, 66, 20)], [(0.05, "ting"), ("@1", "power")]),
 S("bg_gyro", [[(0, 10, G, "shr_t~")] + alt(10, G, ["shr_t~", "shr_s"], 0, 1, 4)], [("prop", "@0+0.3", 1, "ringorbit", 120, 60, 14), ("prop", "@1", 1, "top", 120, 74), ("bubble", "@1", 1, 90, 36, "SPIN A TOP?")], [("@1", "pop")]),
 S("bg_gyro", [[(0, 10, G, "shr_s")]], [("prop", 0, "@1", "top", 110, 74, "fall"), ("text", 0.05, "@1", 90, 40, "STILL = FALL", "r"), ("prop", "@1", 1, "top", 110, 74), ("text", "@1", 1, 90, 40, "SPIN = STAND", "g")],
   [(0.1, "bonk"), ("@1", "ting")]),
 S("bg_gyro", [[(0, 10, G, "shr_t~")]], [("prop", 0, 1, "top", 110, 74), ("text", "@1", 1, 80, 40, "KEEP DIRECTION", "c"), ("prop", "@1", 1, "tape", 90, 54, 40)], [("@1", "ting")]),
 S("bg_gyro", [[(0, 0, G, "trv_t~")] + alt(0, G, ["trv_t~", "trv_wave"], 0.1, 1, 4)], [("prop", 0, 1, "bike8", 100, 72, "go"), ("text", 0.3, 1, 90, 40, "WHEELS SPIN", "f")], [(0.05, "pop")]),
 S("bg_gyro", [[(0, 0, G, "trv_t~"), ("@1", 0, G, "trv_s")]], [("prop", 0, "@1", "bike8", 100, 72, "stop"), ("prop", "@1", 1, "gyro", 120, 70), ("text", "@1", 1, 70, 40, "GYROSCOPE", "f")], [(0.05, "boing"), ("@1", "power")]),
 S("bg_gyro", [[(0, 0, G, "shr_s")]], [("prop", 0, 0.25, "plane", 80, 30), ("prop", 0.25, "@1", "ship", 110, 70), ("prop", 0.45, "@1", "scope", 80, 40), ("prop", "@1", 1, "phone8", 110, 60, 0), ("text", "@1", 1, 80, 40, "TINY ONE!", "f")],
   [(0.25, "pop"), (0.45, "pop"), ("@1", "ting")]),
 S("bg_gyro", [[(0, 0, G, "shr_t~")]], [("prop", 0, 0.5, "phone8", 110, 60, 0), ("prop", 0.5, 1, "phone8", 110, 60, 1), ("text", 0.5, 1, 90, 40, "TURN!", "c")], [(0.5, "pop")]),
 S("bg_gyro", [[(0, 0, G, "shr_t~"), ("@1", 0, G, "shr_u")]], [("prop", 0, 1, "gyro", 90, 70), ("prop", 0, 1, "phone8", 130, 60, 1), ("text", "@1", 1, 70, 40, "SO USEFUL!", "f"), ("tw", "@1", 60, 30)],
   [(0.05, "ting"), ("@1", "pop")]),
 # ---- 18장면 다음 편 예고
 S("bg_nyc", [[(0, 70, G, "spd_s"), ("@0+0.5", 70, G, "spd_u")]], [("text", 0.05, 1, 20, 14, "NEXT", "f"), ("prop", "@1", 1, "portals", 30, 20, 5)], [("@0+0.5", "ting"), ("@1", "power")]),
 S("bg_title", [[(0, 70, G, "spd_s"), ("@1", 70, G, "spd_u")]], [("text", "@1", 1, 60, 14, "NO WAY HOME", "r"), ("tw", "@1", 96, 30), ("prop", 0, 1, "portals", 20, 30, 2)], [("@1", "ting"), ("@2", "pop")]),
]

EP = E.Episode(rec="marvel-08", voice="full_story.wav", out="marvel08_full.mp4", layout="long",
               specs=SPECS, label="마블 예습 8편 · 샹치와 텐 링즈의 전설", group=9)
EP.sway, EP.logo, EP.rev = False, True, "8.0"
if len(EP.specs) == len(EP.cuts): resolve(EP)
if __name__ == "__main__":
    E.main(EP)
