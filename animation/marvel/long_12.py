"""마블 예습 12편 "데드풀과 울버린" 긴 영상 (1920x1080 렌더 → 업로드용 720p, 580.0초). 6~9편과 같은 규칙·엔진.
고정 카메라(줌·팬·흔들림·플래시 없음), 인물 흔들림 없음, 컷 전환 효과음 없음, 오른쪽 위 '엉뚱한 동화극장' 로고 고정, 변하는 장면은 정지 단계로.
컷: 대사(문장) 하나마다 한 컷 (3.2초보다 짧은 문장만 같은 장면 안에서 옆 문장과 묶음) → 114컷. 컷 경계는 실제 무음 한가운데로 맞춘다.
말하는 사람만 입을 움직인다: 데드풀(owner)=dp_t·dp_u~·dp_sit~, 울버린(아빠)=wv_t·wvsad_t, 패러독스(devil)=pdx_t·pdx_point~, 해설 컷은 모두 입 다문 자세.
아이용: 칼·발톱은 허공에서만 휘두르고 서로 멀리 떨어져 있다. 맞는 쪽은 별·넉백(데굴데굴 튕겨 남)·반짝이로만, 피·상처·잘림 없음.
과학 한 스푼(딱지)도 빨간 피 없이: 무릎의 분홍 긁힌 자리 → 노란 혈소판 점 → 그물 → 갈색 딱지 → 새 살.
음성: Release story-marvel-12 녹음 그대로(새 녹음 없음). 영상에는 비명·튀는 음절 4곳만 차분하게 맞춘 사본 marvel12_voice_soft.wav
      (scripts/calm_fix_12.py, 길이 같음 → 시간표 그대로) 를 쓴다.
그림: deadpool.px.js → node animation/marvel/pxbuild_09.mjs animation/marvel/deadpool.px.js
    python3 animation/marvel/long_12.py --list | --measure | --frames 12 300 | --sheet | --poses | --encode720 | (없음: 최종 렌더)
"""
import json, math, os, subprocess, sys, wave
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import cutengine as E
from cutengine import L3
import long_04, long_05, long_06            # 4~6편 소품(포털·별·하트·눈물·사람들·라벨 …)
from long_05 import S, alt, resolve, G, HY

C, lerp, ease = L3.C, L3.lerp, L3.ease
L3.COL.update({"q": "#7fc8a0", "Q": "#4c8c74", "A": "#d86a9a", "S": "#d39a72", "H": "#3a2414",
               "E": "#d8c098", "L": "#c8783a", "l": "#efd9a6", "N": "#d2a862", "P": "#2a1838", "Z": "#e0a040"})     # 그림(px.js)과 같은 색 이름
E.MOUTH.update({"dp_sit": (27.6, 30.6, 4)})          # 앉은 데드풀: 머리가 6px 아래

# ---------------------------------------------------------------- 12편 소품 (그 자리에서만 그림, 화면 번쩍임 없음)
def P_world(cv, d, x, y, u, T, r=14, stage=0, col="b"):
    """우주 하나 (동그란 세상). stage 0 = 멀쩡, 1 = 금이 감, 2 = 조각조각 흩어짐 (단계마다 정지 그림)."""
    if stage < 2:
        d.ellipse((x - r, y - r, x + r, y + r), fill=C(col), outline=C("k")); d.ellipse((x - r * 0.6, y - r * 0.5, x - r * 0.1, y), fill=C("g")); d.ellipse((x + r * 0.2, y + r * 0.2, x + r * 0.6, y + r * 0.6), fill=C("g"))
        d.point((round(x - r * 0.5), round(y - r * 0.6)), fill=C("C"))
        if stage == 1: d.line((x - 2, y - r, x + 2, y - 4, x - 3, y + 3, x + 1, y + r), fill=C("k"), width=1)
    else:
        for j in range(6):
            a = j * math.pi / 3 + 0.4; cx, cy = x + math.cos(a) * (r * 0.55 + 4), y + math.sin(a) * (r * 0.55 + 4)
            d.pieslice((cx - r * 0.5, cy - r * 0.5, cx + r * 0.5, cy + r * 0.5), j * 60, j * 60 + 60, fill=C(col if j % 2 else "n"), outline=C("k"))
def P_pillar(cv, d, x, y, u, T, stage=0, h=40):
    """우주를 붙잡아 주는 금빛 기둥. stage 0 = 튼튼, 1 = 금 감, 2 = 무너져 조각만."""
    if stage < 2:
        d.rectangle((x - 5, y, x + 5, y + h), fill=C("f"), outline=C("Y")); d.rectangle((x - 8, y - 3, x + 8, y), fill=C("O"), outline=C("Y")); d.rectangle((x - 8, y + h, x + 8, y + h + 3), fill=C("O"), outline=C("Y"))
        d.line((x - 2, y + 2, x - 2, y + h - 2), fill=C("O"))
        if stage == 1: d.line((x - 4, y + 8, x + 2, y + 16, x - 3, y + 24), fill=C("k"))
    else:
        for j, (dx, dy) in enumerate([(-14, h - 2), (-2, h), (10, h - 3), (20, h)]): d.rectangle((x + dx, y + dy, x + dx + 8, y + dy + 4), fill=C("f" if j % 2 else "Y"), outline=C("k"))
def P_tempad(cv, d, x, y, u, T):
    """시간 기계 (주황 손바닥 기계)."""
    d.rounded_rectangle((x, y, x + 12, y + 8), 2, fill=C("L"), outline=C("k")); d.rectangle((x + 2, y + 2, x + 9, y + 5), fill=C("O" if int(T * 3) % 2 else "f"))
def P_door(cv, d, x, y, u, T, w=22, h=40):
    """허공에 열린 시간 관리국 문 (주황 테두리 네모 문)."""
    d.rectangle((x, y, x + w, y + h), fill=C("O"), outline=C("L")); d.rectangle((x + 3, y + 3, x + w - 3, y + h - 3), fill=C("Z"))
    for j in range(3): d.point((x + 5 + j * 6, y + 6 + (int(T * 4) + j * 5) % (h - 10)), fill=C("C"))
def P_cat(cv, d, x, y, u, T):
    d.ellipse((x, y, x + 12, y + 7), fill=C("o"), outline=C("k")); d.ellipse((x + 9, y - 5, x + 17, y + 2), fill=C("o"), outline=C("k"))
    d.polygon([(x + 10, y - 3), (x + 11, y - 8), (x + 13, y - 4)], fill=C("o")); d.polygon([(x + 14, y - 4), (x + 16, y - 8), (x + 17, y - 3)], fill=C("o"))
    d.point((x + 12, y - 2), fill=C("k")); d.point((x + 15, y - 2), fill=C("k")); d.line((x, y + 2, x - 5, y - 3 - int(T * 2) % 2), fill=C("o"), width=2)
def P_mind(cv, d, x, y, u, T):
    """카산드라의 마음의 힘: 보라 물결 고리 (제자리에서 크기만 번갈아)."""
    for j in range(3): r = 6 + j * 5 + int(T * 4) % 2; d.arc((x - r, y - r, x + r, y + r), 200, 340, fill=C("v" if j % 2 else "V"))
def P_card(cv, d, x, y, u, T, x1=0, y1=0):
    xx, yy = lerp(x, x1, ease(u)), lerp(y, y1, ease(u)); d.rectangle((xx, yy, xx + 4, yy + 6), fill=C("w"), outline=C("k")); d.point((xx + 2, yy + 3), fill=C("a"))
def P_machine(cv, d, x, y, u, T, stage=0):
    """커다란 기계 (세상을 지우는 기계). 0 = 켜지기 전, 1 = 주황 빛, 2 = 빛과 힘을 뿜음(고정된 빛살), 3 = 펑 멈춤(검게, 김)."""
    d.rectangle((x - 6, y + 30, x + 46, y + 48), fill=C("D"), outline=C("k")); d.ellipse((x, y - 6, x + 40, y + 34), fill=C("e"), outline=C("k")); d.ellipse((x + 6, y, x + 34, y + 28), fill=C("d"))
    core = {0: "D", 1: "o", 2: "f", 3: "K"}[stage]; d.ellipse((x + 12, y + 6, x + 28, y + 22), fill=C(core), outline=C("k"))
    if stage == 2:
        for j in range(10):
            a = j * math.pi / 5; r0, r1 = 24, 34 + (j % 2) * 6
            d.line((x + 20 + math.cos(a) * r0, y + 14 + math.sin(a) * r0 * 0.8, x + 20 + math.cos(a) * r1, y + 14 + math.sin(a) * r1 * 0.8), fill=C("O" if j % 2 else "f"))
        d.point((x + 20, y + 14), fill=C("C"))
    if stage == 1 and int(T * 2) % 2: d.point((x + 20, y + 14), fill=C("f"))
    if stage == 3:
        for j in range(3): d.ellipse((x + 10 + j * 8, y - 10 - j * 3 - int(T * 3 + j) % 3, x + 18 + j * 8, y - 4 - j * 3 - int(T * 3 + j) % 3), fill=C("W"))
def P_halo(cv, d, x, y, u, T):
    """하늘나라로: 위로 올라가는 작은 별빛 (사람 모습 없이). 9편 long_09 과 같은 그림."""
    for j in range(8): yy = y - ((T * 6 + j * 9) % 50); d.point((x + (j * 7) % 30 - 15, yy), fill=C("f" if j % 2 else "w"))
def P_sweat(cv, d, x, y, u, T):
    for j in range(2): yy = y + (int(T * 4) + j * 3) % 6; d.polygon([(x + j * 6, yy), (x + j * 6 + 2, yy + 4), (x + j * 6, yy + 5), (x + j * 6 - 2, yy + 4)], fill=C("c"))
def P_junk(cv, d, x, y, u, T, step=0):
    """사막에 굴러다니는 물건들 (step 마다 자리가 한 칸씩: 정지 단계)."""
    for j, (dx, col) in enumerate([(0, "f"), (30, "b"), (62, "r"), (96, "W"), (128, "g")]):
        xx = x + dx + step * 6; d.ellipse((xx, y + (j % 2) * 4, xx + 8, y + 8 + (j % 2) * 4), fill=C(col), outline=C("k"))
def P_knee(cv, d, x, y, u, T, stage=0):
    """과학 한 스푼: 크게 본 무릎 (피 없이). 0 = 깨끗, 1 = 분홍 긁힌 자리, 2 = 노란 혈소판이 모임, 3 = 그물, 4 = 갈색 딱지, 5 = 딱지 똑 + 새 살."""
    d.rounded_rectangle((x, y, x + 50, y + 26), 10, fill=C("s"), outline=C("k")); d.arc((x + 8, y + 4, x + 42, y + 24), 200, 340, fill=C("S"))
    cx, cy = x + 25, y + 13
    if stage == 1: d.ellipse((cx - 8, cy - 4, cx + 8, cy + 4), fill=C("a"))
    if stage in (2, 3):
        d.ellipse((cx - 8, cy - 4, cx + 8, cy + 4), fill=C("a"))
        for j in range(9): d.ellipse((cx - 7 + (j * 5) % 15, cy - 3 + (j * 3) % 6, cx - 5 + (j * 5) % 15, cy - 1 + (j * 3) % 6), fill=C("f"))
        if stage == 3:
            for j in range(4): d.line((cx - 8 + j * 5, cy - 4, cx - 3 + j * 5, cy + 4), fill=C("O")); d.line((cx - 3 + j * 5, cy - 4, cx - 8 + j * 5, cy + 4), fill=C("O"))
    if stage == 4: d.ellipse((cx - 8, cy - 4, cx + 8, cy + 4), fill=C("j"), outline=C("J")); d.point((cx - 3, cy - 1), fill=C("x"))
    if stage == 5: d.ellipse((cx - 8, cy - 4, cx + 8, cy + 4), fill=C("p")); d.ellipse((x + 52, y + 20, x + 62, y + 25), fill=C("j"), outline=C("J"))
def P_plat(cv, d, x, y, u, T, stage=1):
    """혈소판 그림: 피부 두 겹 사이 구멍으로 노란 점이 모이고(1), 그물처럼 엮여 막는다(2)."""
    d.rectangle((x, y, x + 34, y + 30), fill=C("s"), outline=C("k")); d.rectangle((x + 46, y, x + 80, y + 30), fill=C("s"), outline=C("k"))
    d.rectangle((x + 34, y + 30, x + 46, y + 40), fill=C("s"), outline=C("k")); d.text((x + 2, y + 42), "PLATELETS", fill=C("f"))
    pts = [(x + 36 + (j * 7) % 10, y + 4 + (j * 9) % 24) for j in range(10)] if stage >= 2 else [(x + 36 + (j * 7) % 10 + (10 if j % 3 == 0 else 0) * (1 - min(1, u * 2)), y + 30 - (j * 9) % 28) for j in range(10)]
    for px, py in pts: d.ellipse((px - 2, py - 2, px + 2, py + 2), fill=C("f"), outline=C("Y"))
    if stage >= 2:
        for a in pts[:6]:
            for b in pts[6:]: d.line((a, b), fill=C("O"))
def P_cells(cv, d, x, y, u, T, fill=0.5):
    """딱지 밑 새 살: 아래에서부터 분홍 세포 칸이 차오른다 (fill 만큼, 정지 단계)."""
    d.ellipse((x, y - 6, x + 50, y + 6), fill=C("j"), outline=C("J"))
    n = int(fill * 4)
    for r in range(4):
        for k in range(5):
            if 3 - r < n: d.rectangle((x + k * 10, y + 8 + r * 7, x + k * 10 + 9, y + 14 + r * 7), fill=C("p"), outline=C("A"))
            else: d.rectangle((x + k * 10, y + 8 + r * 7, x + k * 10 + 9, y + 14 + r * 7), outline=C("W"))
def P_bandage(cv, d, x, y, u, T):
    d.rounded_rectangle((x, y, x + 36, y + 12), 5, fill=C("x"), outline=C("k")); d.rectangle((x + 12, y + 2, x + 24, y + 10), fill=C("O"))
    for j in range(4): d.point((x + 4 + j * 9 if j < 2 else x + 4 + j * 9 + 6, y + 6), fill=C("X"))
for _n, _f in list(globals().items()):
    if _n.startswith("P_"): L3.PROPS[_n[2:]] = _f
L3.AMB.update({"bg12_lot": "day", "bg12_party": "dust", "bg12_hq": "dust", "bg12_tva": "dust", "bg12_multi": "stars", "bg12_bar": "dust", "bg12_void": "dust",
               "bg12_camp": "stars", "bg12_lair": "dust", "bg12_machine": "dust", "bg12_home": "dust"})

# ---------------------------------------------------------------- 컷: 문장 하나마다 (짧으면 묶음), 경계는 무음 한가운데
def cuts12(ep, minlen=3.2):
    with wave.open(ep.voice) as w: sr = w.getframerate(); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    hop = sr // 100; n = len(a) // hop; db = 20 * np.log10(np.sqrt(np.mean(a[: n * hop].reshape(n, hop) ** 2, axis=1)) + 1e-9)
    def snap(t):                                        # ±0.6초 안 가장 가까운 무음(-45dB, 0.12초 이상) 한가운데
        i0, i1 = max(0, int((t - 0.6) * 100)), min(n, int((t + 0.6) * 100)); best = None; i = i0
        while i < i1:
            if db[i] < -45:
                j = i
                while j < i1 and db[j] < -45: j += 1
                if j - i >= 12: m = (i + j) / 200; best = m if best is None or abs(m - t) < abs(best - t) else best
                i = j
            else: i += 1
        return best if best is not None else t
    out = []
    for s in ep.S:
        if out and out[-1]["sc"] == s[0] and (out[-1]["b"] - out[-1]["a"] < minlen or s[2] - s[1] < 1.6): out[-1]["b"] = s[2]; out[-1]["s"].append(s)
        else: out.append({"sc": s[0], "a": s[1], "b": s[2], "s": [s]})
    for c in out[1:]: c["a"] = round(snap(c["a"]), 2)
    out[0]["a"] = 0.0
    for i in range(len(out) - 1): out[i]["b"] = out[i + 1]["a"]
    out[-1]["b"] = ep.dur
    return out

L, M, R = 10, 72, 134            # 세 자리 (48px 인물 왼쪽 끝)
SPECS = [
 # ---- 1장면 인트로
 S("bg_title", [[(0, -50, G, "walk:dp"), (0.3, 24, G, "walk:dp"), (0.32, 24, G, "dp_u")], [("@1", 240, G, "walk:wv!"), ("@1+0.5", 120, G, "walk:wv!"), ("@1+0.55", 120, G, "wv_s!")]],
   [("text", 0.05, "@1", 40, 14, "MARVEL STUDY #12", "f"), ("text", "@1", 1, 30, 14, "DEADPOOL & WOLVERINE", "r")], [(0.32, "pop"), ("@1", "ting")]),
 S("bg_night", [[(0, M, G, "wolverine")]], [("text", 0.05, 1, 60, 10, "X-MEN STORY 1", "y"), ("bubble", 0.45, 1, 116, 36, "SNIKT!"), ("bubble", 0.1, 0.45, 20, 30, "REMEMBER?")], [(0.45, "clang")]),
 S("bg_title", [[(0, -50, G, "walk:wv"), (0.3, 24, G, "walk:wv"), (0.32, 24, G, "wv_u")], [("@1", 240, G, "walk:dp!"), ("@1+0.5", 120, G, "walk:dp!"), ("@1+0.55", 120, G, "dp_u!")]],
   [("text", 0.05, "@1", 40, 14, "WOLVERINE IS BACK!", "y"), ("bubble", "@1+0.55", 1, 96, 30, "BLA BLA!")], [(0.32, "ting"), ("@1+0.55", "pop")]),
 S("bg_title", [[(0, 24, G, "wv_s")], [(0, 120, G, "dp_u!"), ("@1", 120, G, "dp_s!")]], [("text", 0, "@1", 60, 14, "DEADPOOL!", "r"), ("prop", "@1", 1, "label", 46, 20, "GROWN-UP MOVIE", "r")], [(0.05, "ting"), ("@1", "bonk")]),
 S("bg_title", [[(0, 24, G, "wv_s"), ("@1", 24, G, "wv_u")], [(0, 120, G, "dp_s!"), ("@1", 120, G, "dp_u!")]], [("prop", 0.05, "@1", "label", 64, 20, "KIDS OK!", "g"), ("prop", 0.2, "@1", "heart2", 96, 40), ("text", "@1", 1, 76, 20, "START!", "f")],
   [(0.05, "ting"), ("@1", "power")]),
 # ---- 2장면 데드풀은 누구?
 S("bg_nyc", [[(0, M, G, "dp_s")]], [("bubble", 0.05, "@1", 110, 24, "WHO?"), ("text", "@1", 1, 10, 30, "WADE WILSON", "f")], [("@1", "ting")]),
 S("bg_nyc", [[(0, M, G, "dp_s")]], [("text", 0.05, 1, 66, 14, "ALL RED!", "r"), ("prop", 0.3, 1, "label", 124, 50, "HEAD", "w"), ("prop", 0.6, 1, "label", 124, 84, "TO TOE", "w")], [(0.05, "pop")]),
 S("bg_nyc", [[(0, M, G, "dp_s!"), ("@1", M, G, "dp_u")]], [("prop", 0.05, "@1", "label", 30, 40, "2 SWORDS", "W"), ("tw", "@1+0.3", 84, 40), ("tw", "@1+0.6", 100, 60), ("text", "@1", 1, 56, 14, "HEALS FAST!", "g")],
   [(0.05, "clang"), ("@1+0.3", "ting")]),
 S("bg_nyc", [alt(M, G, ["dp_s", "dp_u"], "@1", 1, 4)], [("text", 0, "@1", 46, 14, "SPECIAL SKILL?", "f"), ("bubble", "@1", 1, 110, 30, "BLA BLA BLA")], [("@1", "pop")]),
 S("bg_street", [[(0, -50, G, "walk:dp"), (0.5, 60, G, "walk:dp"), (0.55, 60, G, "dp_sword")]], [("bubble", 0.1, 0.55, 30, 24, "BLA BLA"), ("bubble", 0.55, 1, 110, 24, "YAK YAK!")], [(0.55, "pop")]),
 S("bg_street", [[(0, M, G, "dp_u")]], [("bubble", 0.1, 1, 110, 24, "HI, YOU!"), ("prop", 0.3, 1, "label", 130, 70, "YOU", "f")], [(0.1, "pop")]),
 S("bg_street", [[(0, M, G, "dp_u"), ("@1", M, G, "dp_s")]], [("bubble", 0.05, "@1", 110, 24, "LISTENING?"), ("text", "@1", 1, 70, 14, "SO SILLY!", "f")], [("@1", "boing")]),
 S("bg_title", [[(0, M, G, "dp_u~"), ("@1", M, G, "dp_t")]], [("text", 0.05, "@1", 80, 14, "HI!", "f"), ("text", "@1", 1, 56, 14, "I'M DEADPOOL", "r")], [(0.05, "pop")]),
 S("bg_title", [[(0, M, G, "dp_t")]], [("prop", 0.1, 1, "star", 150, 40, 12), ("text", 0.05, 1, 50, 14, "MAIN HERO: ME!", "f")], [(0.1, "ting")]),
 S("bg_title", [[(0, 20, G, "dp_t")], [(0, 128, G, "wvsad_s!")]], [("prop", 0.2, 1, "label", 104, 18, "SIDEKICK?", "y"), ("text", 0.6, 1, 112, 40, "GRR", "r")], [(0.2, "boing")]),
 # ---- 3장면 어벤져스 면접에 떨어지다
 S("bg12_hq", [[(0, M, G, "dp_s"), (0.4, M, G, "dp_u")]], [("bubble", 0.1, 1, 110, 20, "AVENGERS!"), ("prop", 0.4, 1, "heart2", 60, 30), ("prop", 0.72, 1, "heart2", 72, 22)], [(0.4, "ting"), (0.72, "pop")]),
 S("bg12_hq", [[(0, -50, G, "walk:dp"), (0.35, 40, G, "walk:dp"), (0.4, 40, G, "dp_s")], [(0, 132, G, "hap_s!")]], [("text", 0.1, 1, 60, 14, "INTERVIEW", "b"), ("bubble", 0.7, 1, 110, 30, "NAME?")], [(0.4, "pop"), (0.7, "pop")]),
 S("bg12_hq", [[(0, 40, G, "dp_u"), ("@0+0.5", 40, G, "dp_sad")], [(0, 132, G, "hap_s!")]], [("bubble", 0.05, 0.5, 20, 30, "JOKE!"), ("prop", "@0+0.5", 1, "xmarks", 140, 30, 1, 1), ("text", "@0+0.5", 1, 56, 14, "TOO SILLY", "r")],
   [("@0+0.5", "bonk")]),
 S("bg_street", [[(0, M, G, "dp_sad")]], [("prop", 0.2, 1, "tear", 92, 64), ("text", 0.1, 1, 70, 14, "QUIT...", "W")], [(0.1, "pop")]),
 S("bg12_lot", [[(0, 60, G, "wad_s"), ("@0+0.5", 60, G, "wad_u")], [(0, 108, G, "vns_s")], [(0, 150, G, "pet_s")]], [("bubble", 0.1, 0.5, 40, 30, "NICE CAR!"), ("prop", "@0+0.5", 1, "heart2", 120, 40)],
   [(0.1, "pop"), ("@0+0.5", "ting")]),
 # ---- 4장면 생일 파티와 시간 관리국
 S("bg12_party", [[(0, 4, G, "bal_s")], [(0, 56, G, "dpp_s")], [(0, 104, G, "vns_s!")], [(0, 144, G, "pet_s!")]], [("text", 0.1, 1, 80, 28, "PARTY!", "f")], [(0.1, "pop")]),
 S("bg12_party", [[(0, 70, G, "dpp_s"), ("@1+0.7", 70, G, None)], [(0, 140, G, "vns_s!")], [("@1", 26, G, "tva_s"), ("@1+0.3", 30, G, "tva_t"), ("@1+0.7", 30, G, None)]],
   [("prop", 0.1, 1, "door", 6, 50), ("text", 0.1, "@1", 60, 28, "A DOOR?!", "o"), ("text", "@1+0.7", 1, 60, 28, "GONE!", "r")], [(0.1, "power"), ("@1+0.7", "boing")]),
 S("bg12_tva", [[(0, 30, G, "tva_s")], [(0, 90, G, "tva_s!")], [("@1", 150, G, "lok_s!")]], [("bubble", 0.05, "@1", 60, 16, "SEEN THEM?"), ("prop", "@1", 1, "label", 130, 36, "LOKI STORY", "g"), ("text", "@1", 1, 20, 42, "TVA!", "o")],
   [("@1", "ting")]),
 S("bg12_tva", [[(0, 20, G, "dp_s")], [(0, -50, G, None), (0.3, 120, G, "pdx_s!")]], [("text", 0.3, 1, 116, 42, "PARADOX", "f")], [(0.3, "pop")]),
 S("bg12_tva", [[(0, 20, G, "dp_s")], [(0, 120, G, "pdx_t!")]], [("text", 0.3, 1, 60, 42, "BAD NEWS", "r")], [(0.3, "bonk")]),
 S("bg12_tva", [[(0, 10, G, "dp_s"), (0.5, 10, G, "dp_sad")], [(0, 128, G, "pdx_point!~")]], [("prop", 0, 0.5, "world", 60, 24, 12, 0), ("prop", 0.5, 1, "world", 60, 24, 12, 1), ("text", 0.5, 1, 56, 42, "GONE SOON?!", "r")],
   [(0.5, "clang")]),
 S("bg12_multi", [], [("prop", 0, 1, "world", 96, 30, 16, 0), ("prop", 0.3, 1, "pillar", 96, 48), ("text", 0.3, 1, 116, 60, "PILLAR", "f")], [(0.3, "ting")]),
 S("bg12_multi", [[(0, M, G, "wv_u")]], [("prop", 0, 1, "world", 98, 22, 14, 0), ("prop", 0.3, 1, "label", 124, 70, "WOLVERINE", "y")], [(0.3, "ting")]),
 S("bg12_multi", [], [("prop", 0, 1, "world", 96, 24, 14, 0), ("prop", 0.1, 1, "halo", 96, 92), ("prop", 0.4, 1, "heart2", 96, 60), ("text", 0.4, 1, 70, 78, "MISS YOU", "W")], [(0.4, "ting")]),
 S("bg12_multi", [], [("prop", 0, 0.5, "world", 96, 24, 14, 1), ("prop", 0.5, 1, "world", 96, 24, 14, 2), ("prop", 0, 0.5, "pillar", 96, 44, 1), ("prop", 0.5, 1, "pillar", 96, 44, 2),
   ("text", 0.5, 1, 68, 70, "SLOWLY...", "W")], [(0.5, "clang")]),
 # ---- 5장면 시간 기계를 훔쳐 다른 우주로
 S("bg12_tva", [[(0, 30, G, "dp_u"), ("@1", 30, G, "dp_s")], [(0, 130, G, "pdx_s!")]], [("text", 0.05, "@1", 40, 42, "WHAT?!", "f"), ("bubble", "@1", 1, 10, 30, "MY FRIENDS!"), ("prop", "@1", 1, "heart2", 30, 46)],
   [(0.05, "bonk"), ("@1", "ting")]),
 S("bg12_tva", [[(0, 10, G, "dp_s"), (0.3, 60, G, "walk:dp"), (0.35, 60, G, "dp_u")], [(0, 136, G, "pdx_s")]], [("prop", 0, 0.35, "tempad", 104, 70), ("prop", 0.35, 1, "tempad", 88, 40), ("text", 0.4, 1, 20, 42, "TIME MACHINE!", "o")],
   [(0.35, "pop")]),
 S("bg12_multi", [[(0, 10, G, "dp_u"), ("@1", 10, G, "dp_s")]], [("prop", 0, "@1", "portal", 120, 50, 22), ("prop", "@1", 1, "pillar", 120, 40, 0), ("text", "@1", 1, 104, 22, "NEW PILLAR?", "f")],
   [(0.05, "power"), ("@1", "ting")]),
 S("bg12_multi", [[(0, 4, G, "dp_s")], [(0, 52, G, "wvb_s!")], [(0, 96, G, "wv_s!")], [(0, 140, G, "wvb_s!")]], [("text", 0.2, 1, 66, 14, "SO MANY!", "y")], [(0.2, "pop")]),
 S("bg12_multi", [[(0, 4, G, "dp_s")], [(0, 70, G, "wvmini_s!")], [("@0+0.5", 130, G, "wvb_s!")]], [("prop", 0.1, 1, "label", 70, 44, "SHORT", "y"), ("prop", "@0+0.5", 1, "cat", 110, 88), ("prop", "@0+0.5", 1, "label", 128, 30, "CAT", "o")],
   [(0.1, "pop"), ("@0+0.5", "pop")]),
 S("bg12_multi", [[(0, 20, G, "dp_u")], [(0, 120, G, "wvhairy_s!")]], [("text", 0.2, 1, 66, 14, "SO HAIRY!", "h")], [(0.2, "boing")]),
 S("bg12_multi", [[(0, 20, G, "dp_u")], [(0, 120, G, "wvb_s")]], [("bubble", 0.05, 1, 10, 30, "COME ON!"), ("text", 0.5, 1, 96, 30, "NO!", "r")], [(0.5, "bonk")]),
 # ---- 6장면 제일 실망스러운 울버린
 S("bg12_bar", [[(0, -50, G, "walk:dp"), (0.3, 24, G, "walk:dp"), (0.32, 24, G, "dp_s")], [(0, 116, G, "wv_sit!")]], [("text", "@1", 1, 100, 30, "HMPH", "W")], [(0.32, "pop")]),
 S("bg12_bar", [[(0, M, G, "wvsad_s")]], [("prop", 0.2, 1, "label", 20, 40, "YELLOW", "y"), ("prop", 0.45, 1, "label", 130, 40, "BLUE", "b"), ("text", 0.6, 1, 56, 14, "LIKE A COMIC!", "f")],
   [(0.2, "pop"), (0.45, "pop")]),
 S("bg12_bar", [[(0, 130, G, "wvsad_s!")]], [("prop", 0.1, 1, "people", 4, 70, 0), ("bubble", 0.3, 1, 4, 50, "WORST WOLVERINE"), ("prop", 0.6, 1, "tear", 146, 64)], [(0.3, "bonk")]),
 S("bg_night", [[(0, 10, G, "cyclops")], [(0, 72, G, "storm")], [(0, 134, G, "jean")]], [("text", 0.05, 1, 66, 8, "LONG AGO", "W"), ("bubble", 0.3, 1, 60, 22, "WOLVERINE?")], [(0.3, "pop")]),
 S("bg_night", [[("@1", M, G, "wvsad_s")]], [("prop", 0.05, "@1", "halo", 40, 80), ("prop", 0.05, "@1", "halo", 96, 80), ("prop", 0.05, "@1", "halo", 152, 80), ("prop", 0.2, "@1", "heart2", 96, 40),
   ("prop", "@1+0.3", 1, "tear", 92, 64), ("text", "@1", 1, 76, 14, "ALONE", "W")], [(0.2, "ting"), ("@1", "pop")]),
 S("bg12_bar", [[(0, 20, G, "dp_s")], [(0, 120, G, "wvsad_t!")]], [("bubble", 0.05, "@1", 100, 26, "LEAVE ME"), ("prop", "@1", 1, "tear", 136, 64)], [(0.05, "pop")]),
 S("bg12_tva", [[(0, -60, G, "walk:wvsad"), (0.7, 60, G, "walk:wvsad"), (0.72, 60, G, "wvsad_s")], [(0, -10, G, "walk:dp"), (0.7, 110, G, "walk:dp"), (0.72, 110, G, "dp_s")]],
   [("text", 0.1, 1, 70, 42, "COME ON!", "f")], [(0.72, "pop")]),
 # ---- 7장면 공허로 던져지다
 S("bg12_tva", [[(0, 10, G, "dp_s")], [(0, 56, G, "wvsad_s")], [(0, 136, G, "pdx_point!")]], [("text", 0.3, 1, 60, 42, "USELESS!", "r")], [(0.3, "bonk")]),
 S("bg12_tva", [[(0, 30, G, "dp_s"), (0.2, 70, 30, "tum:dp_s"), (0.5, 70, 30, None)], [(0, 80, G, "wvsad_s"), (0.2, 80, 30, "tum:wv_s"), (0.55, 80, 30, None)], [(0, 140, G, "pdx_s!")]],
   [("prop", 0.1, 1, "portal", 80, 46, 24)], [(0.1, "power"), (0.2, "boing")]),
 S("bg12_void", [[(0, 20, G, "dp_s")], [(0, 70, G, "wv_s")]], [("text", 0.05, 1, 70, 8, "THE VOID", "J"), ("prop", "@1", 1, "scraps", 120, 88), ("prop", "@1", 1, "world", 170, 84, 6, 2)], [(0.05, "ting"), ("@1", "pop")]),
 S("bg12_void", [[(0, 60, G, "lok_s")]], [("bubble", 0.05, 0.4, 40, 24, "REMEMBER?"), ("text", 0.4, 1, 40, 14, "TIME TRASH CAN", "J"), ("prop", 0.4, 1, "scraps", 110, 88)], [(0.05, "pop"), (0.4, "ting")]),
 S("bg12_void", [], [("prop", 0.1, 1, "label", 104, 10, "ANT SHIP", "f"), ("prop", 0.5, 1, "label", 4, 26, "BROKEN", "W")], [(0.1, "pop"), (0.5, "pop")]),
 S("bg12_void", [], [("prop", 0, 0.33, "junk", 10, 84, 0), ("prop", 0.33, 0.66, "junk", 10, 84, 1), ("prop", 0.66, 1, "junk", 10, 84, 2), ("text", 0.2, 1, 76, 26, "JUNK!", "J")], [(0.2, "boing")]),
 # ---- 8장면 끝나지 않는 싸움
 S("bg12_void", [[(0, -50, G, "walk:dp"), (1, 60, G, "walk:dp")], [(0, -10, G, "walk:wv"), (1, 110, G, "walk:wv")]], [("bubble", 0.1, 0.5, 40, 20, "BLA BLA"), ("bubble", 0.5, 1, 100, 20, "GRR!")], [(0.1, "pop"), (0.5, "pop")]),
 S("bg12_void", [[(0, 14, G, "dp_sword"), ("@1", 14, G, "dp_s")], [(0, 128, G, "wv_claw!"), ("@1", 128, G, "wv_s!")]], [("prop", 0.05, "@1", "vs", 86, 40), ("pow", "@1", 96, 60, "W"), ("stars", "@1", 1, 96, 50), ("text", "@1", 1, 60, 14, "NO END!", "f")],
   [(0.05, "clang"), ("@1", "bonk")]),
 S("bg12_void", [[(0, 20, G, "dp_u")], [(0, 120, G, "wv_u!")]], [("tw", 0.2, 44, 50), ("tw", 0.5, 144, 50), ("text", 0.2, 1, 66, 14, "HEAL! HEAL!", "g")], [(0.2, "ting"), (0.5, "ting")]),
 S("bg12_void", [[(0, 30, G, "dp_sword")], [(0, 112, G, "wv_s!"), (0.3, 150, 40, "tum:wv_s"), (0.55, 150, G, "wvok_s!")]], [("pow", 0.28, 100, 56, "W"), ("stars", 0.3, 0.55, 160, 40), ("tw", 0.6, 170, 50), ("text", 0.6, 1, 120, 26, "OK!", "g")],
   [(0.28, "bonk"), (0.6, "ting")]),
 S("bg12_void", [[(0, 60, G, "dp_s"), (0.3, 10, 40, "tum:dp_s"), (0.55, 10, G, "dp_u")], [(0, 114, G, "wv_claw!")]], [("pow", 0.28, 92, 56, "W"), ("stars", 0.3, 0.55, 30, 40), ("tw", 0.6, 30, 50), ("text", 0.6, 1, 40, 26, "OK!", "g")],
   [(0.28, "bonk"), (0.6, "ting")]),
 S("bg12_void", [[(0, 20, G, "dp_sit"), ("@1", 20, G, "dp_sit~")], [(0, 116, G, "wv_sit!")]], [("prop", 0.1, 1, "sweat", 40, 50), ("prop", 0.1, 1, "sweat", 150, 50), ("bubble", "@1", 1, 30, 30, "TILL TOMORROW?")],
   [(0.05, "boing")]),
 S("bg12_void", [[(0, 20, G, "dp_sit~")], [(0, 116, G, "wv_sitok!")]], [("bubble", 0.05, 1, 30, 30, "FRIENDS?"), ("prop", 0.5, 1, "heart2", 96, 50)], [(0.5, "ting")]),
 # ---- 9장면 데드풀들 · 도그풀 · 카산드라 노바
 S("bg12_void", [[(0, 10, G, "dp_s")], [(0, 56, G, "wv_s")]], [("text", 0.2, 1, 104, 30, "WHO'S THERE?", "f")], [(0.2, "pop")]),
 S("bg12_void", [[(0, 0, G, "dp_u")], [(0, 50, G, "dpc_s!")], [(0, 98, G, "dpl_s!")], [(0, 144, G, "dpk_s!")]], [("text", 0.2, 1, 56, 14, "DEADPOOLS!", "r")], [(0.2, "boing")]),
 S("bg12_void", [[(0, 20, G, "dp_u")], [(0, 100, G, "dog_s!")]], [("prop", 0.3, 1, "heart2", 130, 40), ("text", "@1", 1, 100, 30, "DOGPOOL", "r")], [(0.3, "ting"), ("@1", "pop")]),
 S("bg12_void", [[(0, M, G, "dog_wag")]], [("prop", 0.3, 1, "label", 118, 70, "TONGUE!", "a"), ("text", 0.05, 1, 60, 14, "RED SUIT", "r")], [(0.3, "boing")]),
 S("bg12_void", [alt(20, G, ["dog_bark", "dog_s"], 0, "@1", 4) + [("@1", 20, G, "dog_s")], [("@1", 240, G, "walk:cas!"), ("@1+0.5", 130, G, "walk:cas!"), ("@1+0.55", 130, G, "cas_s!")]],
   [("text", 0.05, "@1", 60, 26, "WOOF!", "r"), ("text", "@1+0.55", 1, 116, 30, "BOSS", "v")], [(0.05, "pop"), ("@1+0.55", "power")]),
 S("bg12_lair", [[(0, 30, G, "cas_s")], [("@1", 130, G, "professor")]], [("text", 0.05, "@1", 40, 14, "CASSANDRA NOVA", "v"), ("prop", "@1", 1, "label", 70, 30, "TWINS?!", "V")], [(0.05, "ting"), ("@1", "pop")]),
 S("bg12_lair", [[(0, M, G, "cas_think")]], [("prop", 0.2, 1, "mind", 96, 54), ("text", 0.2, 1, 60, 14, "MIND POWER", "V")], [(0.2, "power")]),
 S("bg12_lair", [[(0, 20, G, "cas_s"), ("@1", 20, G, "cas_mind")]], [("prop", 0, 1, "people", 96, 70, 0), ("prop", "@1", 1, "eye", 140, 40, 0), ("prop", "@2", 1, "tear", 110, 64), ("prop", "@2", 1, "tear", 150, 64),
   ("text", 0, "@1", 60, 14, "BAD USE", "r"), ("text", "@2", 1, 60, 14, "SO MEAN!", "r")], [("@1", "power"), ("@2", "bonk")]),
 # ---- 10장면 버려진 히어로들
 S("bg12_camp", [[(0, 10, G, "crd_s")], [(0, 72, G, "sai_s")], [(0, 134, G, "bld_s")]], [("text", 0.1, 1, 60, 14, "THEY FIGHT BACK", "f")], [(0.1, "pop")]),
 S("bg12_camp", [[(0, 10, G, "crd_s")], [(0, 72, G, "sai_s")], [(0, 134, G, "bld_s")]], [("text", 0.1, 1, 50, 14, "FORGOTTEN HEROES", "W")], [(0.1, "ting")]),
 S("bg12_camp", [[(0, 10, G, "crd_throw")], [(0.5, 110, G, "sai_spin")]], [("prop", 0.05, 0.3, "card", 40, 60, 80, 30), ("pow", 0.3, 84, 32, "a"), ("text", 0.32, 0.5, 70, 14, "POP!", "a"), ("text", 0.55, 1, 104, 30, "FAST!", "r")],
   [(0.3, "pop"), (0.55, "clang")]),
 S("bg12_camp", [[(0, M, G, "bld_u")]], [("text", 0.1, 1, 50, 14, "VAMPIRE HUNTER", "W")], [(0.1, "clang")]),
 S("bg12_camp", [[(0, 10, G, "crd_u"), ("@1", 10, G, "crd_s")], [(0, 72, G, "sai_u"), ("@1", 72, G, "sai_s")], [(0, 134, G, "bld_u"), ("@1", 134, G, "bld_s")]],
   [("text", 0.05, "@1", 66, 14, "HEROES!", "f"), ("text", "@1", 1, 60, 14, "FORGOTTEN...", "W"), ("prop", "@1", 1, "tear", 90, 64)], [(0.05, "ting"), ("@1", "pop")]),
 S("bg12_void", [[(0, 0, G, "dp_sword")], [(0, 36, G, "wv_claw")], [(0, 70, G, "crd_throw")], [(0, 150, G, "cas_mind!"), (0.6, 150, G, "cas_dizzy!")]],
   [("pow", 0.3, 136, 40, "W"), ("pow", 0.5, 136, 60, "a"), ("stars", 0.6, 1, 174, 44), ("text", 0.05, 1, 50, 10, "TEAM UP!", "f")], [(0.3, "bonk"), (0.5, "pop"), (0.6, "boing")]),
 # ---- 11장면 울버린이 달라지다
 S("bg12_camp", [[(0, M, G, "wvsad_s"), (0.5, M, G, "wv_s")]], [("text", 0.5, 1, 56, 14, "CHANGING...", "y"), ("prop", 0.5, 1, "heart2", 96, 40)], [(0.5, "ting")]),
 S("bg12_camp", [[(0, 20, G, "wv_s"), ("@1", 20, G, "wvok_s")], [(0, 100, G, "crd_s!")], [(0, 144, G, "sai_s!")]], [("prop", "@1", 1, "heart2", 44, 40), ("text", "@1", 1, 40, 14, "PROTECT!", "f")], [("@1", "ting")]),
 S("bg12_camp", [[(0, 30, G, "wvsad_s")], [(0, 120, G, "dp_s!")]], [("prop", "@1", 1, "tear", 46, 64), ("bubble", "@1", 1, 20, 26, "I'M SO SORRY")], [("@1", "pop")]),
 S("bg12_camp", [[(0, 30, G, "wvsad_s")], [(0, 120, G, "dp_s!")]], [("text", 0.1, 1, 80, 14, "NO JOKES", "W")], [(0.1, "ting")]),
 S("bg12_camp", [[(0, 30, G, "wvsad_s"), ("@1", 30, G, "wv_s")], [(0, 120, G, "dp_u!")]], [("bubble", 0.05, "@1", 80, 26, "LET'S PROTECT"), ("prop", "@1", 1, "people", 70, 10, 0), ("text", "@1", 1, 70, 40, "MY FRIENDS", "f")],
   [(0.05, "ting"), ("@1", "pop")]),
 # ---- 12장면 패러독스의 큰 기계
 S("bg12_void", [[(0, 10, G, "dp_s"), (0.5, 60, G, "walk:dp"), (0.7, 60, G, None)], [(0, 40, G, "wv_s"), (0.55, 70, G, "walk:wv"), (0.75, 70, G, None)], [(0, 144, G, "cas_think!")]],
   [("prop", 0.2, 1, "portal", 84, 64, 22), ("text", 0.1, 1, 60, 10, "BACK HOME", "f")], [(0.2, "power")]),
 S("bg12_machine", [[(0, 30, G, "pdx_s")]], [("prop", 0, 1, "machine", 110, 40, 0), ("text", 0.1, 1, 60, 8, "MEANWHILE...", "o")], [(0.1, "pop")]),
 S("bg12_machine", [[(0, 30, G, "pdx_point")]], [("prop", 0, 1, "machine", 110, 40, 0), ("prop", 0.1, 1, "world", 84, 22, 10, 1), ("text", 0.3, 1, 40, 8, "NOT SLOWLY", "r")], [(0.1, "clang")]),
 S("bg12_machine", [[(0, 30, G, "pdx_u")]], [("prop", 0, 0.3, "machine", 110, 40, 0), ("prop", 0.3, 1, "machine", 110, 40, 1), ("text", 0.3, 1, 40, 8, "ERASE ALL!", "r")], [(0.3, "power")]),
 S("bg12_machine", [[(0, -50, G, "walk:cas"), (0.3, 20, G, "walk:cas"), (0.32, 20, G, "cas_mind")]], [("prop", 0, 1, "machine", 110, 40, 1), ("prop", "@1", 1, "world", 20, 20, 8, 1), ("prop", "@1", 1, "world", 60, 14, 8, 1),
   ("prop", "@1", 1, "world", 100, 10, 8, 1), ("text", "@1", 1, 30, 34, "EVERY UNIVERSE?!", "r")], [(0.32, "power"), ("@1", "clang")]),
 # ---- 13장면 등을 맞대고 버티다
 S("bg12_machine", [[(0, -50, G, "walk:dp"), (0.6, 30, G, "walk:dp"), (0.62, 30, G, "dp_u")], [(0, -100, G, "walk:wv"), (0.6, 70, G, "walk:wv"), (0.62, 70, G, "wv_u")]],
   [("prop", 0, 1, "machine", 120, 40, 1), ("text", 0.62, 1, 40, 8, "STOP IT!", "f")], [(0.62, "pop")]),
 S("bg12_machine", [], [("prop", 0, 0.3, "machine", 76, 40, 1), ("prop", 0.3, 1, "machine", 76, 40, 2), ("text", 0.3, 1, 60, 8, "SO STRONG!", "f")], [(0.3, "power")]),
 S("bg12_machine", [[(0, 40, G, "tva_s"), (0.4, -10, G, "walk:tva!"), (0.6, -10, G, "tva_s!")]], [("prop", 0, 1, "machine", 110, 40, 2), ("bubble", 0.1, 1, 30, 26, "TOO STRONG!")], [(0.1, "pop")]),
 S("bg12_machine", [[(0, 10, G, "dp_u")], [(0, 54, G, "wv_u")]], [("prop", 0, 1, "machine", 120, 40, 2), ("tw", 0.2, 30, 40), ("tw", 0.5, 74, 40), ("text", 0.3, 1, 20, 8, "WE HEAL!", "g")], [(0.2, "ting"), (0.5, "ting")]),
 S("bg12_machine", [[(0, 48, G, "dp_hug")], [(0, 118, G, "wv_hug!")]], [("prop", 0, 1, "machine", 76, 40, 2), ("text", 0.3, 1, 70, 8, "HOLD ON!", "f")], [(0.3, "clang")]),
 S("bg12_machine", [[(0, 48, G, "dp_s!")], [(0, 86, G, "wv_s")]], [("prop", 0, 1, "machine", 130, 40, 2), ("prop", 0.2, 1, "sweat", 54, 50), ("prop", 0.2, 1, "sweat", 110, 50), ("text", 0.4, 1, 20, 8, "BACK TO BACK", "f")],
   [(0.2, "pop")]),
 S("bg12_machine", [[(0, 30, G, "dp_s"), ("@2", 30, G, "dp_t")], [(0, 96, G, "wv_t!"), ("@2", 96, G, "wvok_s!")]], [("prop", 0, 1, "machine", 150, 40, 2), ("bubble", 0.05, "@1", 70, 20, "DON'T LET GO"),
   ("bubble", "@1", "@2", 70, 20, "TO THE END!"), ("bubble", "@2", 1, 6, 20, "KID?!")], [(0.05, "pop"), ("@2", "boing")]),
 S("bg12_machine", [[(0, 30, G, "dp_u~"), ("@1", 30, G, "dp_u")], [(0, 96, G, "wvok_s!")]], [("prop", 0, "@1", "machine", 150, 40, 2), ("prop", "@1", 1, "machine", 150, 40, 3), ("bubble", 0.05, "@1", 6, 20, "SO COOL!"),
   ("pow", "@1", 170, 50, "f"), ("text", "@1+0.2", 1, 70, 8, "STOPPED!", "g")], [("@1", "pop")]),
 S("bg12_multi", [], [("prop", 0, 1, "world", 96, 34, 16, 0), ("prop", 0, 1, "world", 30, 24, 9, 0, "g"), ("prop", 0, 1, "world", 160, 30, 10, 0, "v"), ("prop", 0.2, 1, "pillar", 96, 52),
   ("tw", 0.3, 96, 20), ("text", 0.3, 1, 116, 66, "ALL SAFE!", "g")], [(0.3, "ting")]),
 S("bg12_machine", [[(0, 40, G, "cas_dizzy"), (0.3, 40, G, None)], [("@1", 70, G, "pdx_oops"), ("@1+0.3", 70, G, "pdx_s")], [("@1", 130, G, "tva_s!")]],
   [("prop", 0.05, 0.3, "portal", 64, 64, 22), ("prop", 0.3, "@1", "puff", 60, 70), ("text", "@1", 1, 50, 14, "IN TROUBLE!", "o")], [(0.05, "boing"), ("@1", "bonk")]),
 # ---- 14장면 새 가족
 S("bg12_tva", [[(0, 10, G, "dp_s")], [(0, 52, G, "wv_s")], [(0, 240, G, "walk:b15!"), (0.5, 130, G, "walk:b15!"), (0.52, 130, G, "b15_s!")]], [("text", 0.52, 1, 116, 30, "GOOD AGENT", "f")], [(0.52, "pop")]),
 S("bg12_tva", [[(0, 130, G, "b15_u!")]], [("prop", 0.1, 1, "pillar", 30, 50), ("prop", 0.3, 1, "pillar", 60, 50), ("prop", 0.5, 1, "pillar", 90, 50), ("text", 0.3, 1, 20, 42, "MANY PILLARS", "f")],
   [(0.1, "ting"), (0.3, "ting"), (0.5, "ting")]),
 S("bg12_tva", [[(0, 40, G, "dp_s")], [(0, 130, G, "b15_s!")]], [("prop", 0.1, 1, "heart2", 64, 40), ("prop", "@1", 1, "pillar", 100, 50), ("prop", "@1", 1, "world", 100, 38, 9, 0), ("text", "@1", 1, 20, 42, "YOU TOO!", "g")],
   [(0.1, "pop"), ("@1", "ting")]),
 S("bg12_home", [[(0, 20, G, "dp_s")], [(0, 90, G, "wvok_s!")]], [("text", 0.2, 1, 70, 8, "STAY!", "y"), ("prop", 0.4, 1, "heart2", 76, 40)], [(0.2, "ting")]),
 S("bg12_home", [[(0, 0, G, "dp_s")], [(0, 50, G, "wvok_s")], [(0, 100, G, "vns_u!")], [(0, 144, G, "pet_u!")]], [("prop", 0.2, 1, "heart2", 104, 40), ("prop", 0.4, 1, "heart2", 150, 40), ("text", 0.3, 1, 50, 8, "WELCOME!", "f")],
   [(0.2, "pop"), (0.4, "pop")]),
 S("bg12_home", [[(0, 40, G, "dp_hug")], [(0, 82, G, "wv_hug!")], [(0, 144, G, "bal_s!")]], [("prop", 0.2, 1, "heart2", 86, 34), ("text", 0.3, 1, 70, 8, "FAMILY", "f")], [(0.2, "ting")]),
 S("bg12_home", [[(0, 0, G, "dp_u")], [(0, 50, G, "wvok_s")], [(0, 110, G, "dog_wag!")]], [("prop", 0.2, 1, "heart2", 140, 40), ("text", 0.3, 1, 60, 8, "DOGPOOL TOO!", "r")], [(0.2, "boing")]),
 # ---- 15장면 과학 한 스푼: 딱지의 힘 (피 없이)
 S("bg_science", [[("@1", 30, G, "dp_u")], [("@1", 120, G, "wv_u!")]], [("text", 0, 1, 64, 13, "SCIENCE", "f"), ("tw", "@1+0.3", 54, 40), ("tw", "@1+0.5", 144, 40)], [(0.05, "ting"), ("@1+0.3", "ting")]),
 S("bg_science", [[(0, M, G, "boy")]], [("prop", 0.2, 1, "label", 110, 40, "YOUR BODY", "f"), ("tw", 0.4, 90, 40), ("prop", 0.5, 1, "heart2", 60, 44)], [(0.2, "ting")]),
 S("bg_science", [[(0, 10, G, "boy"), (0.15, 10, 60, "tum:boy"), (0.3, 10, G, "boy")]], [("prop", 0.3, 1, "knee", 110, 50, 1), ("text", 0.35, "@1", 110, 36, "OUCH!", "a"), ("text", "@1", 1, 110, 36, "IT STOPS!", "g")],
   [(0.15, "boing"), ("@1", "ting")]),
 S("bg_science", [], [("prop", 0, 1, "plat", 50, 30, 1), ("text", 0.05, 1, 60, 8, "TINY HELPERS", "f")], [(0.05, "pop")]),
 S("bg_science", [], [("prop", 0, 1, "plat", 50, 30, 2), ("text", 0.05, 1, 76, 8, "A NET!", "O")], [(0.05, "ting")]),
 S("bg_science", [[("@1", 10, G, "wv_t")]], [("prop", 0, 1, "knee", 110, 50, 4), ("text", 0.05, 1, 110, 36, "SCAB", "j")], [(0.05, "pop")]),
 S("bg_science", [[(0, 10, G, "wv_t")]], [("prop", 0, 1, "knee", 110, 50, 4), ("prop", 0.3, 1, "xmarks", 120, 82, 1, 1), ("text", 0.1, 1, 80, 14, "DON'T PICK!", "r")], [(0.3, "bonk")]),
 S("bg_science", [[(0, 10, G, "wv_t")]], [("prop", 0, 0.5, "cells", 110, 40, 0.25), ("prop", 0.5, 1, "cells", 110, 40, 0.5), ("text", 0.1, 1, 100, 14, "NEW SKIN!", "p")], [(0.5, "ting")]),
 S("bg_science", [], [("prop", 0.05, 1, "bandage", 30, 54), ("text", 0.3, 1, 82, 52, "=", "f"), ("prop", 0.3, 1, "knee", 110, 46, 4)], [(0.05, "pop"), (0.3, "pop")]),
 S("bg_science", [], [("prop", 0, 0.5, "cells", 70, 40, 0.5), ("prop", 0.5, 1, "cells", 70, 40, 0.75), ("text", 0.1, 1, 60, 14, "BUSY CELLS", "p")], [(0.5, "ting")]),
 S("bg_science", [], [("prop", 0, 0.5, "knee", 70, 50, 4), ("prop", 0.5, 1, "knee", 70, 50, 5), ("text", 0.5, 1, 70, 36, "POP! ALL BETTER", "g")], [(0.5, "pop")]),
 S("bg_science", [[(0, 20, G, "dp_u")], [(0, 120, G, "boy")]], [("text", 0.1, 1, 14, 30, "3 SECONDS", "r"), ("text", 0.5, 1, 126, 30, "A FEW DAYS", "g")], [(0.1, "pop"), (0.5, "pop")]),
 S("bg_science", [[(0, M, G, "boy")]], [("prop", 0.1, 1, "star", 40, 40, 10), ("tw", 0.3, 96, 40), ("prop", 0.4, 1, "heart2", 150, 40), ("text", 0.3, 1, 60, 14, "LITTLE HERO", "f")], [(0.1, "ting")]),
 # ---- 16장면 다음 편 예고
 S("bg_title", [[(0, 30, G, "old_shield")], [(0, 120, G, "sam_s!"), (0.6, 120, G, "sam_shield!")]], [("text", 0.05, 1, 20, 14, "NEXT", "f"), ("tw", 0.6, 140, 50)], [(0.6, "ting")]),
 S("bg_title", [[(0, M, G, "sam_shield")]], [("text", 0.05, 1, 36, 14, "NEW CAPTAIN AMERICA", "b"), ("tw", 0.3, 96, 40)], [(0.3, "ting")]),
 S("bg_title", [[(0, M, G, "sam_u"), ("@1", M, G, "sam_s")], [("@1", 0, G, "dp_u")], [("@1", 144, G, "wv_u!")]], [("text", 0.05, "@1", 40, 14, "BRAVE NEW WORLD", "b"), ("text", "@1", 1, 80, 14, "BYE!", "f")],
   [(0.05, "power"), ("@1", "ting")]),
]

EP = E.Episode(rec="marvel-12", voice="marvel12_voice_soft.wav", out="marvel12_full.mp4", layout="long",
               specs=SPECS, label="마블 예습 12편 · 데드풀과 울버린", group=9, cuts=cuts12)
EP.sway, EP.logo, EP.rev = False, True, "12.0"
if len(EP.specs) == len(EP.cuts): resolve(EP)

# ---------------------------------------------------------------- 업로드용 720p (25MiB 이하, 넘으면 .part01 … 으로 분할) — 9편과 같은 방법
LIMIT = 25 * 1024 * 1024
def encode720(src=None):
    src = src or EP.out; dst = EP.out.replace(".mp4", "_720p.mp4"); dur = EP.dur
    abr = 64; vbr = int((LIMIT * 8 * 0.94) / dur / 1000) - abr
    common = ["-vf", "scale=1280:720:flags=neighbor", "-c:v", "libx264", "-preset", "slow", "-tune", "animation", "-b:v", f"{vbr}k", "-maxrate", f"{vbr * 2}k", "-bufsize", f"{vbr * 4}k", "-pix_fmt", "yuv420p", "-g", "150"]
    log = os.path.join(EP.rec, "x264_2pass")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, *common, "-pass", "1", "-passlogfile", log, "-an", "-f", "mp4", os.devnull], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, *common, "-pass", "2", "-passlogfile", log, "-c:a", "aac", "-b:a", f"{abr}k", "-movflags", "+faststart", dst], check=True)
    size = os.path.getsize(dst); parts = []
    if size > LIMIT:
        n = math.ceil(size / (LIMIT * 0.95)); seg = dur / n
        for k in range(n):
            p = dst.replace(".mp4", f".part{k + 1:02d}.mp4")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{k * seg:.3f}", "-t", f"{seg:.3f}", "-i", dst, "-c", "copy", "-movflags", "+faststart", p], check=True); parts.append(p)
    return dict(file=dst, mib=round(size / 1048576, 2), video_kbps=vbr, parts=parts)

def sheet(n=60, out=None, idx=None, name="marvel12_check_60cuts.png"):
    """컷 대조 시트: 컷마다 한 장 (번호·시각·배경·첫 문장) — 소품·의상·대본 일치 검수용."""
    from PIL import Image, ImageDraw
    out = out or os.path.join(EP.rec, name); EP.preview = False
    idx = idx if idx is not None else [round(i * (len(EP.cuts) - 1) / (n - 1)) for i in range(n)]
    f = E.F(15, "NanumGothic-ExtraBold.ttf")
    tw, th = 320, 180; cols = 6; im = Image.new("RGB", (cols * tw, math.ceil(len(idx) / cols) * (th + 38)), "#111"); d = ImageDraw.Draw(im)
    for k, ci in enumerate(idx):
        c = EP.cuts[ci]; T = c["a"] + (c["b"] - c["a"]) * 0.7
        fr = EP.small(T).convert("RGB").resize((tw, th), Image.NEAREST); x, y = (k % cols) * tw, (k // cols) * (th + 38)
        im.paste(fr, (x, y + 38)); d.text((x + 4, y + 2), f"#{ci} {int(T // 60)}:{T % 60:04.1f} {EP.specs[ci]['bg']}", fill="#ffe033", font=f)
        d.text((x + 4, y + 19), c["s"][-1][3][:24], fill="#ffffff", font=f)
    im.save(out); return out

def poses_table():
    rows = []
    for ci, sp in enumerate(EP.specs):
        names = sorted({k[3].split(":")[-1].replace("~", "").rstrip("!") for keys in sp["a"] for k in keys if k[3]})
        rows.append((ci, sp["bg"], names))
    return rows

if __name__ == "__main__":
    a = sys.argv
    if "--count" in a: print(len(EP.specs), len(EP.cuts)); sys.exit()
    if "--sheet" in a: print(sheet()); sys.exit()
    if "--sheetall" in a:
        outs = [sheet(idx=list(range(k, min(k + 60, len(EP.cuts)))), name=f"marvel12_check_all_{k // 60 + 1}.png") for k in range(0, len(EP.cuts), 60)]
        print(outs); sys.exit()
    if "--encode720" in a: print(json.dumps(encode720(), ensure_ascii=False)); sys.exit()
    if "--poses" in a:
        for r in poses_table(): print(*r)
        sys.exit()
    E.main(EP)
