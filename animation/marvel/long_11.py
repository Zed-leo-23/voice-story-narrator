"""마블 예습 11편 "블랙 팬서: 와칸다 포에버" 긴 영상 (1920x1080 → 업로드용 1280x720, 566.21초, 75컷). 6~9편과 같은 cutengine·규칙.
고정 카메라(줌·팬·흔들림·플래시 없음), 인물 흔들림 없음, 오른쪽 위 '엉뚱한 동화극장' 로고 고정, 변하는 장면은 정지 단계로.
컷 전환 효과음 없음 ('휙' 소리 대신 장면 안 동작에만 pop·ting 같은 작은 소리, pew 는 쓰지 않음).
아이용: 맞으면 별·데굴데굴·넉백, 피·상처 없음. 슬픈 장면(티찰라, 라몬다)은 조용하게 꽃·눈물·반짝이 가루로만.
소품(창·약초·비브라늄·배·갑옷 조각)은 인물과 따로 그린다.
음성: Release story-marvel-11 녹음 그대로(새 녹음 없음). 비명 사전 검사(scream_scan_11.py, 250Hz) 고음 0건,
      마지막 '와칸다, 포에버!' 외침만 calm_11.py 로 -5dB 낮춘 full_story_calm.wav 를 쓴다. 자막 '구로니까아' → '그러니까아' (8편 v2 와 같음).
그림: node animation/marvel/px_build_08.js animation/marvel/wakanda.px.js  (out/sprites/*.png)
    python3 animation/marvel/long_11.py --list | --measure | --preview | --frames 12 300 | (없음: 최종 렌더)
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cutengine as E
from cutengine import L3
import long_08                              # 앞 편 소품·배경 움직임·글자 테두리(fx8)
from long_05 import S, alt, resolve, G, HY
from PIL import Image

C, lerp, ease = L3.C, L3.lerp, L3.ease
DK = "#8a5a3a"

# ---------------------------------------------------------------- 11편 소품 (그 자리에서만 그림, 화면 플래시 없음)
def P_vib(cv, d, x, y, u, T, n=5):
    """비브라늄 돌무더기: 보라·파랑으로 은은하게 반짝 (반짝이는 점만 바뀐다)."""
    for j in range(n):
        cx = x + (j - n // 2) * 9; cy = y - (j % 2) * 4
        d.polygon([(cx - 5, cy + 4), (cx - 3, cy - 4), (cx + 2, cy - 6), (cx + 5, cy + 4)], fill=C("u"), outline=C("k")); d.point((cx, cy - 2), fill=C("V"))
        if (int(T * 3) + j) % 3 == 0: d.point((cx - 1, cy - 4), fill=C("C"))
def P_herb11(cv, d, x, y, u, T, stage=2, glow=0):
    """하트 모양 보라 약초: stage 0 싹, 1 잎, 2 하트 꽃 (단계 그림). glow 면 둘레가 반짝."""
    if stage == 0: d.line((x + 8, y + 18, x + 8, y + 12), fill=C("G")); d.point((x + 9, y + 11), fill=C("g")); return
    if stage == 1: d.line((x + 8, y + 18, x + 8, y + 8), fill=C("G")); d.ellipse((x + 3, y + 8, x + 8, y + 12), fill=C("g")); d.ellipse((x + 8, y + 7, x + 13, y + 11), fill=C("g")); return
    L3.stamp(cv, "herb", x, y)
    if glow:
        r = 12 + int(T * 4) % 2; d.ellipse((x + 8 - r, y + 7 - r, x + 8 + r, y + 7 + r), outline=C("V"))
def P_spearP(cv, d, x, y, u, T, rot=0): L3.stamp(cv, "spear11", x, y, False, rot)
def P_shield11(cv, d, x, y, u, T): L3.stamp(cv, "shield_s", x, y)
def P_talon(cv, d, x, y, u, T, dx=0, dy=0):
    """와칸다의 하늘 배 (검은 몸 + 금빛 줄 + 보라 엔진 빛)."""
    xx = x + dx * ease(u); yy = y + dy * ease(u)
    d.polygon([(xx, yy + 6), (xx + 14, yy), (xx + 44, yy + 2), (xx + 52, yy + 7), (xx + 44, yy + 12), (xx + 10, yy + 12)], fill=C("d"), outline=C("k"))
    d.line((xx + 12, yy + 6, xx + 44, yy + 6), fill=C("y")); d.rectangle((xx + 34, yy + 3, xx + 42, yy + 5), fill=C("c"))
    f = 3 + int(T * 10) % 2; d.rectangle((xx - f, yy + 5, xx, yy + 8), fill=C("V"))
def P_rope11(cv, d, x, y, u, T, dx=0, dy=0, len_=18):
    xx = x + dx * ease(u); yy = y + dy * ease(u); d.line((xx, yy, xx, yy + len_), fill=C("y"))
def P_healbed(cv, d, x, y, u, T):
    d.rectangle((x, y, x + 46, y + 6), fill=C("d"), outline=C("k")); d.rectangle((x + 4, y + 6, x + 8, y + 16), fill=C("D")); d.rectangle((x + 38, y + 6, x + 42, y + 16), fill=C("D"))
    for j in range(3): xx = x + 4 + ((T * 20 + j * 14) % 40); d.line((xx, y - 2, xx, y - 6), fill=C("V"))
def P_detector(cv, d, x, y, u, T, ping=1):
    """비브라늄 찾는 기계: 상자 + 안테나 + 퍼져 나가는 동그라미 (같은 모양이 커지며 반복)."""
    d.rectangle((x, y, x + 22, y + 16), fill=C("W"), outline=C("k")); d.rectangle((x + 3, y + 3, x + 12, y + 10), fill=C("n")); d.point((x + 17, y + 5), fill=C("r" if int(T * 3) % 2 else "g"))
    d.line((x + 11, y, x + 11, y - 10), fill=C("k")); d.ellipse((x + 9, y - 13, x + 13, y - 9), fill=C("r"))
    if ping:
        for j in range(2): r = 4 + ((T * 14 + j * 10) % 20); d.arc((x + 11 - r, y - 11 - r, x + 11 + r, y - 11 + r), 200, 340, fill=C("c"))
def P_pings(cv, d, x, y, u, T):
    """바다 위에서 아래로 내려가는 찾기 신호."""
    for j in range(3): yy = y + ((T * 24 + j * 16) % 48); d.arc((x - 16, yy - 6, x + 16, yy + 6), 20, 160, fill=C("c"))
def P_boat11(cv, d, x, y, u, T):
    d.polygon([(x, y + 8), (x + 56, y + 8), (x + 48, y + 18), (x + 8, y + 18)], fill=C("w"), outline=C("k")); d.rectangle((x + 16, y - 2, x + 34, y + 8), fill=C("W"), outline=C("k"))
    d.rectangle((x + 20, y + 1, x + 24, y + 4), fill=C("n")); d.line((x + 40, y + 8, x + 40, y - 10), fill=C("k"))
    for j in range(4): d.point((x - 4 + ((T * 6 + j * 15) % 66), y + 19), fill=C("c"))
def P_bigwave(cv, d, x, y, u, T, stage=1):
    """거대한 물결: stage 1 작게, 2 크게, 3 화면을 덮음 (단계 그림, 거품만 움직임)."""
    h = {1: 24, 2: 46, 3: 70}[stage]
    d.polygon([(0, 108), (0, 108 - h * 0.6), (40, 108 - h), (90, 108 - h * 0.8), (140, 108 - h), (192, 108 - h * 0.7), (192, 108)], fill=C("b"))
    for j in range(10): xx = (j * 21 + int(T * 8)) % 192; d.ellipse((xx, 108 - h - 2 + (j % 3) * 3, xx + 5, 108 - h + 2 + (j % 3) * 3), fill=C("w"))
    d.line((0, 108 - h * 0.6 + 6, 192, 108 - h * 0.7 + 6), fill=C("n"))
def P_fire11(cv, d, x, y, u, T, stage=0):
    """장례 옷 태우기: 0 하얀 옷 + 작은 불, 1 옷이 반, 2 하얀 재와 반짝이만 위로 (불꽃은 작게, 무섭지 않게)."""
    d.rectangle((x - 12, y + 8, x + 12, y + 11), fill=C("j"))
    if stage < 2:
        w = 12 if stage == 0 else 6; d.rectangle((x - w, y + 1, x + w, y + 8), fill=C("w"), outline=C("W"))
    k = int(T * 6) % 2
    for j, dx in enumerate((-5, 0, 5)):
        hh = 6 + ((j + k) % 2) * 2 - stage * 2; d.polygon([(x + dx - 3, y + 8), (x + dx, y + 8 - hh), (x + dx + 3, y + 8)], fill=C("o" if j % 2 else "f"))
    for j in range(6): d.point((x - 8 + j * 3, y - 4 - ((T * 8 + j * 5) % 24)), fill=C("f" if j % 2 else "w"))
def P_africa(cv, d, x, y, u, T):
    pts = [(x, y), (x + 14, y - 6), (x + 30, y - 4), (x + 40, y + 6), (x + 36, y + 18), (x + 28, y + 30), (x + 22, y + 44), (x + 16, y + 40), (x + 12, y + 24), (x - 2, y + 14)]
    d.polygon(pts, fill=C("t"), outline=C("k"))
    if int(T * 3) % 2: d.text((x + 18, y + 10), "*", fill=C("u"))
    else: d.text((x + 18, y + 10), "*", fill=C("V"))
def P_huts(cv, d, x, y, u, T):
    """시골 나라인 척: 반투명 돔 + 오두막 그림을 앞에 씌운다."""
    ov = Image.new("RGBA", (192, 108), (0, 0, 0, 0)); L3.stamp(ov, "bg_village11", 0, 0); a = ov.split()[3].point(lambda v: v * 0.85); ov.putalpha(a); cv.alpha_composite(ov)
    d.arc((-10, 10, 202, 190), 180, 360, fill=C("V"))
def P_bgswap(cv, d, x, y, u, T, name="bg_title"):
    """같은 컷 안에서 다른 곳으로 (단계 그림): 배경을 통째로 바꿔 그린다."""
    cv.alpha_composite(L3.img(name)); L3.ambient(cv, d, name, T)
def P_seawin(cv, d, x, y, u, T):
    """둥근 창 속 바닷속 왕국 (신전 + 거품)."""
    d.ellipse((x - 20, y - 16, x + 20, y + 16), fill=C("L"), outline=C("y"), width=2); d.polygon([(x - 10, y + 10), (x, y - 6), (x + 10, y + 10)], fill=C("Q"))
    for j in range(4): d.point((x - 12 + j * 8, y + 6 - ((T * 8 + j * 4) % 18)), fill=C("c"))
def P_drips(cv, d, x, y, u, T):
    for j in range(3): d.point((x + j * 6, y + ((T * 20 + j * 7) % 16)), fill=C("c"))
def P_glowdots(cv, d, x, y, u, T, n=14):
    for j in range(n):
        if (int(T * 4) + j) % 3: d.point(((j * 37) % 192, 20 + (j * 23) % 60), fill=C("c" if j % 2 else "C"))
def P_fish11(cv, d, x, y, u, T, n=3, glow=0):
    for j in range(n):
        fx = (x + j * 40 + T * 10) % 200 - 8; fy = y + j * 12 + math.sin(T * 2 + j) * 2
        d.ellipse((fx, fy, fx + 10, fy + 5), fill=C("n" if not glow else "c")); d.polygon([(fx, fy + 2), (fx - 4, fy - 1), (fx - 4, fy + 6)], fill=C("n" if not glow else "c"))
        if glow: d.point((fx + 3, fy + 2), fill=C("C")); d.point((fx + 6, fy + 2), fill=C("f"))
def P_angler(cv, d, x, y, u, T):
    d.ellipse((x, y, x + 26, y + 18), fill=C("D"), outline=C("k")); d.polygon([(x, y + 9), (x - 8, y + 2), (x - 8, y + 16)], fill=C("D"))
    d.line((x + 20, y + 2, x + 26, y - 8, x + 32, y - 6), fill=C("e")); r = 2 + int(T * 4) % 2; d.ellipse((x + 32 - r, y - 6 - r, x + 32 + r, y - 6 + r), fill=C("f"))
    d.point((x + 20, y + 6), fill=C("w")); [d.point((x + 22 + q * 2, y + 12), fill=C("w")) for q in range(3)]
def P_squid(cv, d, x, y, u, T):
    d.ellipse((x, y, x + 14, y + 20), fill=C("p"), outline=C("k")); [d.line((x + 2 + q * 3, y + 20, x + 2 + q * 3, y + 30 + (q % 2) * 2), fill=C("p")) for q in range(4)]
    for q in range(3):
        if (int(T * 3) + q) % 3 == 0: d.ellipse((x + 3 + q * 3, y + 6, x + 5 + q * 3, y + 8), fill=C("C"))
    if int(T * 3) % 2: d.text((x + 18, y + 2), "~", fill=C("c"))
def P_sun11(cv, d, x, y, u, T, depth=44):
    """햇빛 줄기가 위에서 일정 깊이까지만 (200m)."""
    for j in range(5): xx = x + j * 30; d.line((xx, 0, xx + 10, depth), fill=C("f" if j % 2 else "O"))
def P_press(cv, d, x, y, u, T, n=3, big=0):
    """위에서 꾹 누르는 물: 아래 화살표 (크기는 단계)."""
    s = 6 if not big else 10
    for j in range(n):
        xx = x + j * (s * 3); off = int(T * 4) % 2
        d.rectangle((xx - 1, y + off, xx + 1, y + s + off), fill=C("w")); d.polygon([(xx - s // 2, y + s + off), (xx + s // 2, y + s + off), (xx, y + s + s // 2 + off)], fill=C("w"))
def P_sub11(cv, d, x, y, u, T, dy=0, light=0):
    yy = y + dy * ease(u)
    d.ellipse((x, yy, x + 30, yy + 14), fill=C("y"), outline=C("k")); d.ellipse((x + 18, yy + 3, x + 26, yy + 10), fill=C("c"), outline=C("k")); d.rectangle((x + 10, yy - 4, x + 16, yy), fill=C("Y"))
    if light: d.polygon([(x + 30, yy + 7), (x + 60, yy - 4), (x + 60, yy + 18)], fill=C("O"))
def P_nail(cv, d, x, y, u, T):
    """손가락 끝 손톱 위에 작은 코끼리가 꾹."""
    d.rounded_rectangle((x, y + 16, x + 20, y + 50), 6, fill=C("s"), outline=C("k")); d.rounded_rectangle((x + 4, y + 18, x + 16, y + 28), 3, fill=C("p"), outline=C("k"))
    ex, ey = x - 4, y - 2 + (int(T * 4) % 2)
    d.ellipse((ex, ey, ex + 22, ey + 14), fill=C("e"), outline=C("k")); d.ellipse((ex + 16, ey - 4, ex + 28, ey + 8), fill=C("e"), outline=C("k")); d.line((ex + 27, ey + 4, ex + 29, ey + 14), fill=C("e"), width=2)
    for lx in (3, 9, 14): d.rectangle((ex + lx, ey + 12, ex + lx + 3, ey + 19), fill=C("e"))
    d.point((ex + 23, ey), fill=C("k"))
def P_ear(cv, d, x, y, u, T, muffle=1):
    d.ellipse((x, y, x + 14, y + 22), fill=C("s"), outline=C("k")); d.arc((x + 3, y + 4, x + 11, y + 16), 90, 270, fill=C("S"))
    if muffle:
        for j in range(3): r = 6 + j * 5 + int(T * 4) % 2; d.arc((x - r - 4, y + 11 - r, x - 4 + r, y + 11 + r), 120, 240, fill=C("n"))
        d.text((x + 16, y - 4), "?", fill=C("f"))
def P_idea(cv, d, x, y, u, T):
    d.ellipse((x, y, x + 10, y + 10), fill=C("f"), outline=C("k")); d.rectangle((x + 3, y + 10, x + 7, y + 13), fill=C("W"))
    if int(T * 4) % 2: [d.line((x + 5 + dx, y - 3, x + 5 + dx * 2, y - 6), fill=C("f")) for dx in (-4, 0, 4)]
def P_sweat(cv, d, x, y, u, T):
    for j in range(2): yy = y + ((T * 10 + j * 6) % 12); d.polygon([(x + j * 6, yy), (x + j * 6 + 2, yy + 4), (x + j * 6 - 2, yy + 4)], fill=C("c"))
def P_sand(cv, d, x, y, u, T):
    for j in range(5): r = 2 + ((T * 6 + j * 2) % 6); xx = x + j * 10; d.ellipse((xx - r, y - r * 0.6, xx + r, y + r * 0.6), outline=C("x"))
def P_meter(cv, d, x, y, u, T, v0=1.0, v1=1.0, label="POWER"):
    v = lerp(v0, v1, u); d.rectangle((x, y, x + 40, y + 6), fill=C("k")); d.rectangle((x + 1, y + 1, x + 1 + 38 * v, y + 5), fill=C("c" if v > 0.5 else ("f" if v > 0.25 else "r")))
    d.text((x, y - 9), label, fill=C("w"))
def P_memory(cv, d, x, y, u, T, who="ram_soft"):
    """떠오르는 기억: 구름 안에 반투명 인물 (가만히)."""
    d.ellipse((x - 6, y - 4, x + 58, y + 62), fill=C("U"))
    im = L3.img(who).copy(); a = im.split()[3].point(lambda v: v * 0.7); im.putalpha(a)
    if im.size == (50, 50): im = im.resize((60, 60), Image.NEAREST)
    cv.alpha_composite(im, (x - 2, y - 2))
    for j in range(3): d.ellipse((x + 50 + j * 6, y + 62 + j * 5, x + 54 + j * 6, y + 66 + j * 5), fill=C("U"))
def P_redcloud(cv, d, x, y, u, T):
    """마음속 화: 머리 위 작은 회색 먹구름 + 꼬불 선 (무섭지 않게, 붉은색 없음)."""
    for j in range(5): a = T * 2 + j * 1.25; d.ellipse((x + math.cos(a) * 10 - 6, y + math.sin(a) * 4 - 4, x + math.cos(a) * 10 + 6, y + math.sin(a) * 4 + 4), fill=C("D"))
    d.line((x - 4, y + 8, x, y + 12, x - 3, y + 15), fill=C("f"))
def P_seaweed(cv, d, x, y, u, T):
    for j in range(5):
        xx = x + j * 8; sw = math.sin(T * 2 + j) * 2; d.line((xx, y, xx + sw, y - 20 - (j % 2) * 6), fill=C("u"), width=2); d.ellipse((xx + sw - 2, y - 24 - (j % 2) * 6, xx + sw + 2, y - 20 - (j % 2) * 6), fill=C("V"))
for _n, _f in list(globals().items()):
    if _n.startswith("P_"): L3.PROPS[_n[2:]] = _f

L3.AMB.update({"bg_space11": "stars", "bg_crater11": "day", "bg_city11": "day", "bg_village11": "day", "bg_lab11": "lab", "bg_funeral11": "day", "bg_ocean11": "day",
               "bg_deep11": "water", "bg_throne11": "dust", "bg_dorm11": "dust", "bg_talokan11": "water", "bg_ancestral11": "stars", "bg_deck11": "day",
               "bg_desert11": "day", "bg_beach11": "day", "bg_science11": "water", "bg_pool11": "day", "bg_wakfield": "day", "bg_title": "stars"})

SH = lambda x, y=G: ("spearP", x + 33, y - 17)          # 슈리 팬서(_u) 손 위치에 창

# ---------------------------------------------------------------- 컷 (75)
SPECS = [
 # ---- 1장면 인트로
 S("bg_title", [[(0, -50, G, "walk:pan"), (0.4, 70, G, "walk:pan"), (0.42, 70, G, "pan_s"), ("@1", 70, G, "pan_u")]],
   [("text", 0.05, "@1", 66, 14, "MARVEL 11", "f"), ("text", "@1", 1, 50, 14, "WAKANDA FOREVER", "u"), ("tw", "@1", 104, 50)], [(0.42, "pop"), ("@1", "ting")]),
 S("bg_wakfield", [[(0, 20, G, "cap_stand")], [(0.1, 210, G, "walk:pan!"), (0.45, 110, G, "walk:pan!"), (0.47, 110, G, "pan_s!")]],
   [("text", 0.47, "@1", 90, 14, "BLACK PANTHER", "w"), ("bubble", "@1", 1, 96, 26, "REMEMBER?")], [(0.47, "pop"), ("@1", "ting")]),
 S("bg_city11", [[(0, 30, G, "pan_s"), ("@1", 30, G, "pan_t")]], [("text", 0.05, "@1", 100, 14, "WAKANDA", "u"), ("prop", "@1", 1, "seawin", 140, 40), ("text", "@1+0.3", 1, 110, 64, "SEA KINGDOM", "c")],
   [(0.05, "ting"), ("@1", "pop")]),
 S("bg_title", [[(0, 40, G, "shu_sad"), ("@1", 40, G, None)], [("@1", 40, G, "shp_u")]], [("prop", 0.1, "@1", "tear", 77, 64), ("text", 0.05, "@1", 110, 30, "A LITTLE SAD", "c"), ("text", "@1", 1, 110, 30, "VERY BRAVE!", "f"), ("tw", "@1", 80, 50)],
   [("@1", "power")]),
 # ---- 2장면 와칸다, 비브라늄
 S("bg_space11", [], [("prop", 0, 1, "africa", 80, 40), ("text", 0.05, "@1", 20, 14, "WHERE IS WAKANDA?", "w"), ("text", "@1", 1, 130, 50, "SECRET!", "u")], [(0.05, "pop"), ("@1", "ting")]),
 S("bg_space11", [], [("proj", 0.05, 0.7, 10, 0, 86, 86, "meteor", 0), ("pow", 0.7, 96, 92, "o"), ("prop", 0.7, 1, "puff", 96, 92), ("text", 0.05, 1, 110, 14, "LONG AGO", "f")], [(0.7, "bonk")]),
 S("bg_crater11", [[(0, 10, G, "wak_s"), ("@0+0.6", 10, G, "wak_u")]], [("prop", 0, 1, "vib", 96, 86, 6), ("glow", 0.2, 1, 96, 82, 4, 22, "V"), ("text", 0.2, 1, 120, 14, "VIBRANIUM", "u"), ("text", 0.55, 1, 108, 26, "SUPER STRONG", "w")],
   [(0.2, "ting"), (0.6, "pop")]),
 S("bg_wakfield", [[(0, 20, G, "cap_s"), (0.15, 20, G, "cap_u"), ("@1", 20, G, None)], [("@1", 130, G, "wak_u!")]],
   [("prop", 0.15, "@1", "shield11", 50, 36), ("text", 0.15, "@1", 70, 14, "VIBRANIUM SHIELD", "f"), ("prop", "@1", 1, "talon", -40, 20, 160, 0), ("text", "@1+0.3", 1, 40, 60, "FLYING SHIP", "w")],
   [(0.15, "ting"), ("@1", "power")]),
 S("bg_city11", [[(0, 70, 34, "lie:wak_s"), (0.45, 70, G, None)], [(0.45, 70, G, "wak_u")]], [("prop", 0, 0.45, "healbed", 66, 82), ("text", 0.05, 0.45, 60, 14, "HEALING BED", "c"), ("tw", 0.45, 100, 50), ("text", 0.5, 1, 60, 14, "SHINY CITY!", "f")],
   [(0.45, "ting"), (0.5, "pop")]),
 S("bg_city11", [[(0, 210, G, "walk:off!"), (0.3, 130, G, "walk:off!"), (0.32, 130, G, "off_s!"), ("@1", 130, G, None)]],
   [("prop", 0, "@1", "vib", 50, 90, 4), ("bubble", 0.32, "@1", 90, 26, "VIBRANIUM?"), ("prop", "@1", 1, "huts", 0, 0), ("text", "@1+0.2", 1, 60, 14, "SHH! SECRET", "f")],
   [(0.32, "pop"), ("@1", "ting")]),
 # ---- 3장면 블랙 팬서, 가족
 S("bg_throne11", [[(0, 70, G, "tch_s"), ("@0+0.5", 70, G, "pan_s"), ("@1", 70, G, "tch_s")]],
   [("text", 0.05, "@0+0.5", 40, 14, "KING", "y"), ("text", "@0+0.5", "@1", 40, 14, "= BLACK PANTHER", "w"), ("prop", "@1", 1, "herb11", 136, 50, 2, 1), ("text", "@1+0.3", 1, 110, 74, "HEART HERB", "u")],
   [("@0+0.5", "pop"), ("@1", "ting")]),
 S("bg_wakfield", [[(0, -40, G, "walk:pan"), ("@1", 150, G, "walk:pan"), ("@1+0.02", 150, G, None)], [("@1", 70, G, "tch_s")]],
   [("text", 0.05, "@1", 40, 14, "FAST & STRONG", "f"), ("prop", 0.1, "@1", "sand", 10, 92), ("text", "@1+0.1", 1, 60, 14, "KING TCHALLA", "w")], [(0.05, "power"), ("@1", "ting")]),
 S("bg_throne11", [[(0, 70, G, "tch_s")], [(0.05, 10, G, "ram_s")], [("@1", 130, G, "shu_s!")]],
   [("prop", 0.05, 1, "label", 4, 30, "QUEEN RAMONDA", "y"), ("prop", "@1", 1, "label", 120, 30, "SHURI", "c")], [(0.05, "pop"), ("@1", "pop")]),
 S("bg_lab11", [[(0, 30, G, "shu_work"), ("@1", 30, G, "shu_wow")], [("@1", 130, G, "irn_s!")]],
   [("prop", 0, 1, "tablet", 90, 52), ("text", 0.05, "@1", 90, 40, "INVENTOR", "c"), ("text", "@1", 1, 60, 14, "GENIUS!", "f"), ("tw", "@1", 120, 40)], [(0.05, "pop"), ("@1", "ting")]),
 # ---- 4장면 티찰라와의 이별
 S("bg_throne11", [[(0, 80, G, "tch_s"), ("@1", 80, 34, "lie:tch_sleep")], [(0, 10, G, "shu_s"), ("@1", 10, G, "shu_sad")]],
   [("prop", "@1", 1, "healbed", 76, 82), ("text", 0.05, "@1", 60, 14, "A SAD DAY", "c"), ("text", "@1", 1, 80, 14, "SICK...", "W")], [("@1", "boing")]),
 S("bg_lab11", [alt(40, G, ["shu_work", "shu_s"], 0, "@1", 6) + [("@1", 40, G, "shu_sad")]],
   [("prop", 0, 1, "vial", 110, 56), ("prop", 0, 1, "clock", 156, 64), ("text", 0.05, "@1", 90, 40, "ALL NIGHT", "f"), ("text", "@1", 1, 90, 40, "NOT YET...", "W")], [(0.05, "pop"), ("@1", "boing")]),
 S("bg_funeral11", [[("@1", 20, G, "wkw_s")] + alt(20, G, ["wkw_u", "wkw_s"], "@1", 1, 6), [("@1", 80, G, "wkw_s")] + alt(80, G, ["wkw_s", "wkw_u"], "@1", 1, 6), [("@1", 140, G, "wkw_u!")] + alt(140, G, ["wkw_u!", "wkw_s!"], "@1", 1, 6)],
   [("prop", 0, "@1", "flowers", 60, 84, 5), ("tw", 0.05, 96, 40), ("tw", 0.2, 80, 30), ("text", 0.05, "@1", 50, 14, "GOODBYE, KING", "w"), ("prop", "@1", 1, "notes", 60, 30)],
   [(0.05, "ting"), ("@1", "pop")]),
 S("bg_lab11", [[(0, 70, G, "shu_sad")] + alt(70, G, ["shu_sad", "shu_mad"], 0.3, 1, 4)], [("prop", 0.1, 0.3, "tear", 107, 64), ("prop", 0.3, 1, "redcloud", 96, 40), ("text", 0.2, 1, 10, 14, "SAD & ANGRY", "W")], [(0.3, "boing")]),
 # ---- 5장면 바닷속 사람들
 S("bg_city11", [[("@1", 210, G, "walk:off!"), ("@1+0.8", 130, G, "walk:off!"), ("@2", 130, G, "off_s!")]],
   [("text", 0.05, "@1", 60, 14, "1 YEAR LATER", "f"), ("prop", "@2", 1, "vib", 40, 90, 4), ("bubble", "@2", 1, 80, 26, "MINE!"), ("bubble", "@1+0.8", "@2", 110, 26, "?")], [(0.05, "ting"), ("@2", "pop")]),
 S("bg_deck11", [[(0, 20, G, "sci_t~")] + alt(20, G, ["sci_t~", "sci_u"], 0.3, 1, 4)], [("prop", 0.1, 1, "detector", 110, 72), ("text", 0.1, 1, 90, 20, "FINDER MACHINE", "f")], [(0.1, "pop")]),
 S("bg_deep11", [], [("prop", 0, "@1", "pings", 96, 6), ("prop", "@1", 1, "vib", 96, 94, 5), ("glow", "@1", 1, 96, 90, 4, 18, "V"), ("text", "@1", "@2", 70, 14, "FOUND IT!", "f"), ("text", "@2", 1, 80, 14, "BUT...", "W")],
   [("@1", "ting"), ("@2", "boing")]),
 S("bg_deck11", [[(0, 120, G, "sci_s!"), (0.35, 120, G, "sci_dizzy!")], [(0.1, -40, G, "walk:tlk"), (0.3, 60, G, "walk:tlk"), (0.32, 60, G, "tlk_punch"), ("@1", 60, G, "tlk_sing")]],
   [("pow", 0.33, 120, 60, "c"), ("stars", 0.35, "@1", 130, 34), ("text", 0.05, 0.3, 60, 14, "BLUE PEOPLE", "c"), ("prop", "@1", 1, "notes", 80, 30)], [(0.33, "bonk"), ("@1", "ting")]),
 S("bg_deck11", [[(0, 100, G, "sci_dizzy"), (0.3, 150, 20, "sci_dizzy"), (0.5, 180, 50, "tum:sci_dizzy"), (0.55, 180, 50, None)], [(0, 40, G, "tlk_sing")]],
   [("prop", 0, 1, "notes", 60, 30), ("prop", 0.55, 1, "splash", 178, 56), ("text", 0.55, 1, 100, 14, "SPLASH!", "c")], [(0.55, "boing")]),
 # ---- 6장면 네이머
 S("bg_beach11", [[(0, 10, G, "shu_s")], [(0, 40, G, "ram_s")], [(0.15, 150, G, "nam_s!"), ("@1", 110, G, "walk:nam!"), (0.95, 110, G, "nam_s!")]],
   [("prop", 0.15, 0.4, "splash", 168, 74), ("prop", "@1", 1, "drips", 122, 60), ("text", 0.05, "@1", 70, 14, "THE SEA KING", "c")], [(0.15, "boing")]),
 S("bg_beach11", [[(0, 100, G, "nam_s!"), (0.1, 100, 14, "fly:nam_fly!"), ("@1", 100, G, "nam_s!")]],
   [("text", 0.05, "@1", 10, 14, "ANKLE WINGS!", "w"), ("prop", "@1", 1, "label", 96, 30, "NAMOR", "g"), ("text", "@2", 1, 10, 14, "KING OF TALOKAN", "c")], [(0.1, "power"), ("@1", "pop"), ("@2", "ting")]),
 S("bg_beach11", [[(0, 10, G, "shu_s")], [(0, 40, G, "ram_s")], [(0, 120, G, "nam_t!~")] + alt(120, G, ["nam_t!~", "nam_mad!~"], 0.1, 1, 4)],
   [("bubble", 0.05, 1, 80, 20, "BRING THE MAKER"), ("prop", 0.3, 1, "detector", 150, 40, 0)], [(0.05, "pop")]),
 S("bg_beach11", [[(0, 10, G, "shu_s")], [(0, 40, G, "ram_s")], [(0, 120, G, "nam_mad!~"), ("@1", 120, G, "nam_s!")]],
   [("bubble", 0.05, "@1", 90, 20, "OR I ATTACK!"), ("prop", "@1", 1, "seawin", 96, 30), ("text", "@1+0.2", 1, 70, 54, "TALOKAN", "c")], [(0.05, "bonk"), ("@1", "ting")]),
 S("bg_talokan11", [[(0, 10, G, "tlk_s")], [(0, 140, G, "tlk_s!")], [("@2", 74, G, "nam_weak")]],
   [("prop", 0, 1, "vib", 96, 96, 4), ("text", 0.05, "@1", 60, 14, "HIDDEN TOO", "c"), ("prop", "@1", 1, "pings", 96, 4), ("prop", "@2", 1, "sweat", 116, 50), ("bubble", "@2+0.3", 1, 120, 30, "FOUND US?")],
   [("@1", "pop"), ("@2", "boing")]),
 # ---- 7장면 리리
 S("bg_wakfield", [[(0, 10, G, "walk:shu"), (0.5, 60, G, "walk:shu"), (0.52, 60, G, "shu_s")], [(0, -30, G, "walk:oko"), (0.5, 20, G, "walk:oko"), (0.52, 20, G, "oko_s")]],
   [("prop", 0.55, 1, "talon", 100, 30, 90, -30), ("text", 0.05, 1, 110, 14, "TO AMERICA", "f"), ("prop", 0.1, 1, "label", 6, 26, "GENERAL OKOYE", "r")], [(0.52, "pop"), (0.55, "power")]),
 S("bg_dorm11", [[(0, 10, G, "shu_s"), (0.05, 10, G, "shu_wow")], [(0, 40, G, "oko_s")], [("@1", 130, G, "rir_s!")]],
   [("bubble", 0.05, "@1", 60, 26, "!?"), ("text", "@1", 1, 120, 30, "AGE 19", "f"), ("prop", "@2", 1, "label", 110, 14, "RIRI WILLIAMS", "o")], [(0.05, "pop"), ("@1", "pop"), ("@2", "ting")]),
 S("bg_dorm11", [[(0, 90, G, "rir_work"), ("@1", 90, G, "rir_s")], [("@1", 10, G, "shu_smile")]],
   [("prop", 0, 1, "armor", 140, 54), ("text", 0.05, "@1", 10, 14, "HOMEMADE ARMOR", "r"), ("prop", "@1", 1, "heart2", 50, 40)], [(0.3, "clang"), ("@1", "ting")]),
 S("bg_dorm11", [[(0, 20, G, "shu_work"), ("@1", 20, G, "shu_s")], [(0, 80, G, "rir_work"), ("@1", 80, G, "rir_wow")], [("@1", 210, G, "walk:tlk!"), (1, 150, G, "walk:tlk!")]],
   [("prop", 0, "@1", "tablet", 50, 50), ("text", 0.05, "@1", 60, 14, "MAKERS!", "f"), ("bubble", "@1+0.3", 1, 90, 26, "!?")], [(0.05, "pop"), ("@1", "boing")]),
 S("bg_deep11", [[(0, 30, 0, "shu_s"), (1, 30, 40, "shu_s")], [(0, 80, 0, "rir_s"), (1, 80, 40, "rir_s")], [(0, 130, 0, "tlk_s!"), (1, 130, 40, "tlk_s!")]],
   [("prop", 0, 1, "bubbles", 40, 100), ("text", 0.05, 1, 60, 6, "DOWN TO THE SEA", "c")], [(0.05, "boing")]),
 # ---- 8장면 탈로칸
 S("bg_talokan11", [[(0, 10, G, "shu_wow")], [(0, 40, G, "rir_wow")]], [("text", 0.05, "@1", 110, 14, "TALOKAN", "c"), ("prop", "@1", 1, "glowdots", 0, 0), ("tw", "@1", 96, 40)], [(0.05, "ting"), ("@1", "ting")]),
 S("bg_talokan11", [[(0, -40, 20, "tlk_s"), ("@1", 200, 20, "tlk_s")], [("@1", 20, G, "shu_s")], [("@1", 120, G, "nam_t!~")] + alt(120, G, ["nam_t!~", "nam_s!"], "@1", 1, 4)],
   [("prop", 0, "@1", "fish11", 10, 60, 3), ("text", 0.05, "@1", 60, 80, "SWIM LIKE FISH", "c")], [(0.05, "pop"), ("@1", "pop")]),
 S("bg_village11", [[(0, 70, G, "nam_weak"), (0.5, 210, G, "walk:nam")], [(0.1, -60, G, "walk:off"), (0.5, 60, G, "walk:off"), (0.55, 60, G, "off_s")]],
   [("text", 0.05, 1, 60, 14, "LONG LONG AGO", "f"), ("prop", 0.55, 1, "sweat", 150, 50), ("text", 0.6, 1, 120, 30, "SICK...", "W")], [(0.1, "pop"), (0.6, "boing")]),
 S("bg_deep11", [[(0, 60, G, "nam_s"), ("@1", 60, G, "nam_mad")]], [("prop", 0, "@1", "seaweed", 120, 94), ("text", 0.05, "@1", 100, 14, "MAGIC SEAWEED", "u"), ("text", "@1", 1, 100, 14, "NO TRUST", "r")],
   [(0.05, "ting"), ("@1", "bonk")]),
 S("bg_talokan11", [[(0, 20, G, "shu_s"), ("@2", 20, G, "shu_mad")], [(0, 120, G, "nam_s!"), ("@1", 120, G, "nam_t!~")] + alt(120, G, ["nam_t!~", "nam_s!"], "@1", "@2", 4)],
   [("prop", 0.05, "@1", "heart2", 70, 40), ("bubble", "@1", "@2", 40, 20, "FIGHT WITH ME"), ("bubble", "@2", 1, 10, 20, "NO!")], [(0.05, "ting"), ("@1", "pop"), ("@2", "bonk")]),
 # ---- 9장면 나키아, 물결, 라몬다
 S("bg_talokan11", [[(0, -40, G, "walk:nak"), (0.4, 50, G, "walk:nak"), (0.42, 50, G, "nak_s"), (0.6, 50, G, "walk:nak!"), (1, -60, G, "walk:nak!")], [(0, 100, G, "shu_s"), (0.6, 100, G, "walk:shu!"), (1, -20, G, "walk:shu!")], [(0, 140, G, "rir_s"), (0.6, 140, G, "walk:rir!"), (1, 20, G, "walk:rir!")]],
   [("prop", 0.42, 1, "label", 30, 26, "NAKIA", "g"), ("text", 0.6, 1, 110, 14, "ESCAPE!", "f")], [(0.42, "pop"), (0.6, "ting")]),
 S("bg_city11", [[(0, 110, G, "nam_mad!")], [("@2", 200, G, "walk:tlk!"), (1, 150, G, "walk:tlk!")]],
   [("text", 0.05, "@1", 20, 14, "NAMOR IS ANGRY", "r"), ("prop", "@1", "@2", "bigwave", 0, 0, 1), ("prop", "@2", 1, "bigwave", 0, 0, 2), ("text", "@1", 1, 20, 30, "BIG WAVE!", "c")], [("@1", "boing"), ("@2", "boing")]),
 S("bg_city11", [[(0, 60, G, "ram_u"), (0.4, 60, G, "dust1:ram_u"), (0.55, 60, G, "dust2:ram_u"), (0.7, 60, G, "dust3:ram_u")]],
   [("prop", 0, 0.4, "bigwave", 0, 0, 2), ("text", 0.05, 0.4, 20, 14, "PROTECT WAKANDA", "y"), ("prop", 0.7, 1, "flowers", 50, 86, 4), ("tw", 0.72, 80, 40)], [(0.4, "ting"), (0.72, "ting")]),
 S("bg_throne11", [[(0, 70, G, "shu_sad")]], [("prop", 0, 1, "flowers", 10, 86, 2), ("prop", 0, 1, "flowers", 140, 86, 2), ("prop", 0.2, 1, "tear", 107, 64), ("text", "@1", 1, 60, 14, "ALL ALONE", "W")], [("@1", "boing")]),
 # ---- 10장면 새 블랙 팬서
 S("bg_lab11", [[(0, 40, G, "shu_mad"), ("@1", 40, G, "shu_work")]], [("text", 0.05, "@1", 90, 40, "I WILL DO IT", "f"), ("prop", "@1", 1, "tablet", 100, 50)], [(0.05, "pop"), ("@1", "pop")]),
 S("bg_lab11", [[(0, 40, G, "shu_work"), ("@1", 40, G, "shu_u"), ("@2", 40, G, "shu_s")]],
   [("prop", 0, 0.12, "herb11", 110, 62, 0), ("prop", 0.12, 0.24, "herb11", 110, 62, 1), ("prop", 0.24, "@1", "herb11", 110, 62, 2, 1), ("glow", "@1", "@2", 60, 60, 4, 20, "V"),
    ("prop", "@2", 1, "bgswap", 0, 0, "bg_ancestral11"), ("bubble", "@2+0.2", 1, 90, 30, "BROTHER?")], [(0.12, "pop"), (0.24, "ting"), ("@1", "power")]),
 S("bg_ancestral11", [[(0, 20, G, "shu_s")], [(0, 210, G, "walk:kil!"), (0.4, 120, G, "walk:kil!"), (0.42, 120, G, "kil_s!"), ("@1", 120, G, "kil_t!~")]],
   [("bubble", 0.1, 0.4, 60, 30, "!?"), ("prop", 0.42, 1, "label", 100, 20, "KILLMONGER", "y")], [(0.42, "pop")]),
 S("bg_ancestral11", [[(0, 20, G, "shu_s"), ("@1", 20, G, "shu_mad"), ("@2", 20, G, "shu_s"), ("@3", 20, G, "shp_u")], [(0, 120, G, "kil_t!~"), ("@2", 120, G, None)]],
   [("bubble", 0.05, "@1", 90, 26, "REVENGE?"), ("prop", "@1", "@2", "redcloud", 56, 40), ("prop", "@2", 1, "bgswap", 0, 0, "bg_lab11"), ("text", "@3", 1, 80, 30, "NEW BLACK PANTHER", "f"), ("tw", "@3", 54, 50)],
   [("@1", "boing"), ("@2", "pop"), ("@3", "power")]),
 # ---- 11장면 마지막 싸움
 S("bg_deck11", [[(0, -40, G, "walk:shp"), (0.4, 20, G, "walk:shp"), (0.42, 20, G, "shp_s")], [(0, -80, G, "walk:oko"), (0.4, 60, G, "walk:oko"), (0.42, 60, G, "oko_s")], [("@1", 210, G, "walk:tlk!"), (1, 140, G, "walk:tlk!")]],
   [("text", 0.05, "@1", 80, 14, "TO THE SEA", "c"), ("text", "@1", 1, 60, 14, "FINAL BATTLE", "r")], [(0.42, "pop"), ("@1", "clang")]),
 S("bg_deck11", [[(0, 40, G, "irh_s"), (0.4, 40, 10, "irh_u"), ("@1", 40, 10, "irh_blast")], [(0, 140, G, "tlk_s!"), ("@1+0.3", 140, G, "tlk_dizzy!")]],
   [("prop", 0.1, "@1", "jetflame", 62, 62), ("prop", "@1", 1, "label", 10, 4, "IRONHEART", "r"), ("pow", "@1+0.3", 146, 60, "c"), ("stars", "@1+0.35", 1, 150, 34)],
   [(0.1, "power"), ("@1+0.3", "bonk")]),
 S("bg_deck11", [[(0, 210, G, "walk:mbk!"), (0.4, 120, G, "walk:mbk!"), (0.42, 120, G, "mbk_s!"), ("@1", 120, G, "mbk_t!~")] + alt(120, G, ["mbk_t!~", "mbk_shout!~"], "@1", 1, 4), [(0, 20, G, "shp_s")]],
   [("prop", 0.42, "@1", "label", 90, 20, "MBAKU", "x"), ("bubble", "@1", 1, 30, 20, "FOR WAKANDA!")], [(0.42, "pop"), ("@1", "clang")]),
 S("bg_deck11", [[(0, 110, G, "mbk_shout!~"), ("@1", 110, G, "mbk_s!"), ("@1+0.4", 150, G, "tum:mbk_s"), ("@1+0.8", 160, G, "mbk_s!")], [(0, 20, G, "shp_u"), ("@2", 20, G, "shp_s")], [("@1", 70, 10, "nam_fly"), ("@1+0.4", 100, G, "nam_punch")]],
   [("pow", "@1+0.4", 136, 60, "c"), ("stars", "@1+0.8", 1, 176, 34), ("text", "@1", "@2", 30, 14, "TOO STRONG!", "c"), ("prop", "@2", 1, "idea", 44, 26)],
   [(0.05, "clang"), ("@1+0.4", "bonk"), ("@2", "ting")]),
 S("bg_ocean11", [[("@1", 70, 26, "nam_dizzy")]],
   [("prop", 0, "@1", "meter", 76, 50, 1.0, 0.3, "WATER = POWER"), ("prop", "@1", 1, "talon", 50, 4), ("prop", "@1", 1, "rope11", 80, 16, 0, 0, 12)], [(0.05, "pop"), ("@1", "power")]),
 S("bg_desert11", [[(0, -20, 26, "nam_dizzy"), ("@1", 80, 26, "nam_dizzy"), ("@1+0.05", 80, 26, None)], [("@1", 110, G, "nam_weak")], [("@1", 20, G, "shp_s")]],
   [("prop", 0, "@1", "talon", -40, 4, 100, 0), ("prop", 0, "@1", "rope11", -10, 16, 100, 0, 12), ("text", 0.05, "@1", 110, 40, "HOT & DRY", "o"), ("prop", "@1", 1, "sweat", 150, 50), ("prop", "@1", 1, "meter", 120, 30, 0.3, 0.1, "POWER")],
   [(0.05, "power"), ("@1", "boing")]),
 S("bg_desert11", [alt(40, G, ["shp_punch", "shp_block"], 0, "@1", 6) + [("@1", 40, G, "shp_kick")], alt(100, G, ["nam_punch!", "nam_mad!"], 0, "@1", 6) + [("@1+0.2", 130, 60, "tum:nam_dizzy"), ("@1+0.6", 116, 50, "lie:nam_dizzy")]],
   [("prop", 0, "@1", "sand", 80, 94), ("pow", "@1+0.15", 104, 60, "f"), ("stars", "@1+0.6", 1, 150, 56)], [(1 / 6, "clang"), (3 / 6, "clang"), ("@1+0.15", "bonk")]),
 # ---- 12장면 복수 대신 평화
 S("bg_desert11", [[(0, 60, G, "shp_u")], [(0, 116, 50, "lie:nam_dizzy")]], [("prop", 0, 1) + SH(60), ("text", "@1", 1, 30, 14, "REVENGE...?", "r")], [(0.05, "clang")]),
 S("bg_desert11", [[(0, 60, G, "shp_u")], [(0, 116, 50, "lie:nam_dizzy")]], [("prop", 0, 1) + SH(60), ("prop", 0.1, 1, "memory", 4, 4, "ram_soft"), ("bubble", "@1", 1, 80, 14, "LET IT GO, SHURI")], [(0.1, "ting")]),
 S("bg_desert11", [[(0, 60, G, "shp_down"), ("@1", 60, G, "shp_t~")], [(0, 116, 50, "lie:nam_dizzy"), ("@1", 120, G, "nam_bow!")]],
   [("prop", 0, 1, "spearP", 70, 92, 90), ("prop", "@2", 1, "heart2", 86, 30), ("prop", "@2", 1, "heart2", 136, 30), ("prop", "@2+0.3", 1, "tear", 147, 64)], [(0.05, "clang"), ("@2", "ting")]),
 S("bg_desert11", [[(0, 60, G, "shp_t~")] + alt(60, G, ["shp_t~", "shp_hold"], 0.1, 1, 4), [(0, 120, G, "nam_bow!")]],
   [("prop", 0, 1, "spearP", 70, 92, 90), ("bubble", 0.05, "@1", 60, 20, "LET'S STOP"), ("text", "@1", 1, 30, 14, "WAKANDA + TALOKAN", "f"), ("text", "@2", 1, 70, 26, "TOGETHER", "g")], [(0.05, "pop"), ("@2", "ting")]),
 S("bg_desert11", [[(0, 60, G, "shp_s"), ("@2", 60, G, "shp_u")], [(0, 120, G, "nam_bow!")]],
   [("prop", 0, 1, "spearP", 70, 92, 90), ("text", "@1", 1, 80, 14, "PEACE", "g"), ("prop", "@1", 1, "flowers", 20, 90, 5), ("text", "@2", 1, 60, 26, "A TRUE KING", "f"), ("tw", "@2", 90, 40)],
   [("@1", "ting"), ("@2", "power")]),
 # ---- 13장면 바닷가, 꼬마 티찰라
 S("bg_beach11", [[(0, 50, G, "shuw_sad")]], [("prop", 0, 0.4, "fire11", 120, 84, 0), ("prop", 0.4, "@1", "fire11", 120, 84, 1), ("prop", "@1", 1, "fire11", 120, 84, 2), ("prop", "@1", 1, "tear", 87, 64), ("prop", "@1+0.4", 1, "tear", 83, 70)],
   [(0.4, "pop"), ("@1", "ting")]),
 S("bg_beach11", [[(0, 30, G, "shuw_s")], [(0.15, 210, G, "walk:nak!"), (0.7, 150, G, "walk:nak!"), (0.72, 150, G, "nak_s!")], [(0.15, 180, G, "walk:tsn!"), (0.7, 110, G, "walk:tsn!"), (0.72, 110, G, "tsn_s!")]],
   [("text", 0.05, "@1", 60, 14, "A SURPRISE!", "f"), ("prop", "@1", 1, "memory", 4, 4, "tch_s")], [(0.05, "ting"), (0.72, "pop")]),
 S("bg_beach11", [[(0, 30, G, "shuw_s")], [(0, 110, G, "tsn_s!"), ("@1", 110, G, "tsn_t!~")], [(0, 150, G, "nak_s!")]],
   [("text", 0.05, "@1", 40, 14, "TCHALLA'S SON!", "f"), ("bubble", "@1+0.2", 1, 100, 26, "MY NAME...")], [(0.05, "ting"), ("@1", "pop")]),
 S("bg_beach11", [[(0, 30, G, "shuw_s"), ("@1", 66, G, "shuw_hug")], [(0, 110, G, "tsn_t!~"), ("@1", 98, G, "tsn_hug!")]],
   [("prop", 0, "@1", "label", 90, 26, "TCHALLA", "y"), ("prop", "@1", 1, "heart2", 104, 30), ("prop", "@1+0.4", 1, "heart2", 90, 22)], [(0.05, "pop"), ("@1", "ting")]),
 S("bg_city11", [[(0, 20, G, "shp_s"), ("@1", 20, G, "shp_u")], [(0, 70, G, "tsn_s"), ("@1", 70, G, "tsn_u")], [(0, 130, G, "wkw_s!"), ("@1", 130, G, "wkw_u!")]],
   [("text", 0.05, "@1", 50, 14, "THE STORY GOES ON", "w"), ("text", "@1", 1, 50, 14, "WAKANDA FOREVER", "u"), ("tw", "@1", 40, 40), ("tw", "@1+0.3", 100, 40)], [(0.05, "ting"), ("@1", "power")]),
 # ---- 14장면 과학 한 스푼: 깊은 바다
 S("bg_lab11", [[(0, 10, G, "shu_t~")] + alt(10, G, ["shu_t~", "shu_smile"], 0.1, 1, 4)], [("text", 0, 1, 80, 40, "SCIENCE", "f"), ("prop", "@1", 1, "seawin", 130, 70), ("bubble", "@2", 1, 70, 20, "HOW DEEP?")], [(0.05, "ting"), ("@2", "pop")]),
 S("bg_science11", [], [("prop", 0, 1, "sub11", 80, 4, 40), ("prop", "@1", 1, "sun11", 30, 44), ("prop", "@1", 1, "label", 130, 40, "200 M", "f"), ("text", 0.05, "@1", 120, 70, "DARKER...", "w")],
   [(0.05, "boing"), ("@1", "ting")]),
 S("bg_science11", [], [("prop", 0, 1, "sub11", 80, 70, 0, 1), ("text", 0.05, "@1", 20, 74, "DARK AS NIGHT", "w"), ("prop", "@1", 1, "press", 60, 10, 4)], [(0.05, "pop"), ("@1", "boing")]),
 S("bg_science11", [], [("prop", 0, 1, "sub11", 80, 70, 0, 1), ("prop", 0, "@1", "press", 60, 10, 4), ("prop", "@1", 1, "press", 50, 6, 4, 1), ("prop", "@1", 1, "label", 120, 94, "DEEPEST", "r")], [(0.05, "boing"), ("@1", "pop")]),
 S("bg_lab11", [[("@1", 210, G, "walk:mbk!"), (1, 140, G, "walk:mbk!")]], [("prop", 0, 1, "nail", 60, 46), ("text", 0.05, "@1", 100, 40, "SO HEAVY!", "f"), ("text", 0.3, "@1", 90, 54, "ELEPHANT ON NAIL", "w")],
   [(0.05, "bonk"), ("@1", "pop")]),
 S("bg_pool11", [[(0, 10, G, "mbk_t~")] + alt(10, G, ["mbk_t~", "mbk_s"], 0.1, 1, 4)], [("prop", 0, 1, "ear", 110, 60), ("prop", 0, 1, "bubbles", 90, 108), ("text", 0.05, 1, 80, 14, "EARS GO POP?", "b")], [(0.05, "pop")]),
 S("bg_pool11", [[(0, 10, G, "mbk_t~")] + alt(10, G, ["mbk_t~", "mbk_u"], 0.1, 1, 4)], [("prop", 0, 1, "ear", 110, 60, 0), ("prop", 0, 1, "press", 104, 34, 2), ("text", 0.05, 1, 70, 14, "WATER PUSHES", "b")], [(0.05, "pop")]),
 S("bg_deep11", [], [("prop", 0, "@1", "fish11", 10, 40, 3, 0), ("prop", "@1", 1, "fish11", 10, 40, 3, 1), ("text", 0.05, "@1", 40, 14, "LIFE DOWN HERE", "c"), ("text", "@1", 1, 40, 14, "THEY GLOW!", "f")],
   [(0.05, "pop"), ("@1", "ting")]),
 S("bg_deep11", [], [("prop", 0, "@1", "glowdots", 0, 0, 20), ("prop", "@1", 1, "angler", 40, 50), ("prop", "@2", 1, "squid", 140, 30), ("text", "@1", "@2", 30, 14, "A LITTLE LAMP", "f"), ("text", "@2", 1, 30, 14, "LIGHT SIGNALS", "c")],
   [(0.05, "ting"), ("@1", "pop"), ("@2", "pop")]),
 S("bg_talokan11", [[(0, 20, G, "tlk_s")], [(0, 120, G, "shu_smile!")]], [("prop", 0, 1, "glowdots", 0, 0, 20), ("glow", 0.1, 1, 50, 70, 4, 20, "c"), ("text", 0.1, 1, 60, 14, "BLUE GLOW", "c")], [(0.1, "ting")]),
 # ---- 15장면 다음 편 예고
 S("bg_title", [[(0, -40, G, "walk:dpl"), (0.4, 70, G, "walk:dpl"), (0.42, 70, G, "dpl_u")]], [("text", 0.05, 1, 20, 14, "NEXT", "f"), ("bubble", 0.45, 1, 110, 26, "BLAH BLAH!")], [(0.42, "pop")]),
 S("bg_title", [[(0, 30, G, "dpl_s"), ("@2", 30, G, "dpl_u")], [(0, 210, G, "walk:wlv!"), (0.3, 120, G, "walk:wlv!"), (0.32, 120, G, "wlv_s!"), ("@2", 120, G, "wlv_u!")]],
   [("text", "@1", 1, 20, 14, "DEADPOOL & WOLVERINE", "r"), ("tw", "@2", 60, 40), ("tw", "@2+0.3", 140, 40), ("text", "@2", 1, 70, 90, "SEE YOU!", "f")], [(0.32, "pop"), ("@1", "ting"), ("@2", "ting")]),
]

EP = E.Episode(rec="marvel-11", voice="full_story_calm.wav", out="marvel11_full.mp4", layout="long",
               specs=SPECS, label="마블 예습 11편 · 블랙 팬서: 와칸다 포에버", group=9)
for s in EP.S: s[3] = s[3].replace("구로니까아", "그러니까아")      # 자막만 (녹음은 그대로)
EP.sway, EP.logo, EP.rev = False, True, "11.0"
if len(EP.specs) == len(EP.cuts): resolve(EP)
if __name__ == "__main__":
    E.main(EP)
