"""마블 예습 4편 쇼츠 (1080x1920, 60초 이내). 긴 영상과 같은 컷 엔진, 문장마다 한 컷.
세이프존: 제목·자막·핵심 그림을 위 SAFE_TOP(290px) ~ 아래 SAFE_BOTTOM(1500px) 안에 (유튜브 채널 그리드 3:4 크롭 y240~1680 에서 안 잘림).
    python3 animation/marvel/short_04.py [--preview | --measure | --frames 3 20 | --crop34 3 20]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cutengine as E
import long_04                          # 4편 소품·배경 움직임 설정을 함께 쓴다
from PIL import Image

G, HY = 48, 29
# 문장 첫머리 → 장면 (문장마다 한 컷)
BY_START = {
 "둠스데이": dict(bg="bg_title", a=[[(0, -50, G, "run:cap"), (0.5, 20, G, "run:cap"), (0.55, 20, G, "cap_hero")], [(0.3, 192 - 50, G, "walk:irn!"), (0.6, 120, G, "walk:irn!"), (0.65, 120, G, "irn_u!")]],
                fx=[("tw", 0.6, 36, 36), ("tw", 0.7, 136, 36)], sfx=[(0.55, "ting"), (0.65, "pop")]),
 "어벤져스를": dict(bg="bg_nyc", a=[[(0, 0, G, "cap_stand")], [(0.15, 46, G, "irn_s")], [(0.3, 92, G, "thr_s")], [(0.45, 138, G, "wid_s")]],
                fx=[("pow", 0.15, 70, 92, "W"), ("pow", 0.3, 116, 92, "W"), ("pow", 0.45, 162, 92, "W")], sfx=[(0.15, "pop"), (0.3, "pop"), (0.45, "pop")]),
 "토르의 동생": dict(bg="bg_shield", a=[[(0, 20, G, "slv_s"), (0.4, 4, G, "slv_u")], [(0.25, 80, G, "lok_s"), (0.5, 80, G, "lok_u")]],
                fx=[("proj", 0, 0.6, 140, 62, 140, 62, "cube", 0), ("glow", 0.1, 0.25, 96, 62, 6, 28, "c"), ("proj", 0.6, 1, 100, 40, 100, 40, "cube", 0), ("pow", 0.25, 104, 92, "c")], sfx=[(0.25, "pop")]),
 "하늘에": dict(bg="bg_nycsky", a=[], fx=[("prop", 0, 1, "portal", 96, 22, 30), ("prop", 0.4, 1, "bike", 70, 24, -50, 40), ("prop", 0.6, 1, "bike", 110, 22, 50, 30)], sfx=[(0.4, "pew")]),
 "이 작은": dict(bg="bg_towertop", a=[[(0, 60, G - 26, "lok_t~"), (0.5, 60, G - 26, "lok_u~")]], fx=[("proj", 0, 1, 168, 48, 168, 48, "cube", 0), ("glow", 0.5, 1, 168, 48, 4, 18, "c")], sfx=[(0.5, "power")]),
 "그래서 닉": dict(bg="bg_bridge", a=[[(0, 192 - 50, G, "walk:fury!"), (0.5, 72, G, "walk:fury!"), (0.55, 72, G, "fury_t!")]], fx=[("text", 0.6, 1, 20, 20, "AVENGERS", "f")], sfx=[(0.6, "ting")]),
 "아이언맨, 캡틴": dict(bg="bg_title", a=[[(0.0, 0, G, "irn_u")], [(0.15, 36, G, "cap_hero")], [(0.3, 72, G, "thr_u")], [(0.45, 108, HY, "hlk_u")], [(0.6, 150, G, "wid_u!")]],
                fx=[("pow", 0.0, 24, 92, "W"), ("pow", 0.15, 60, 92, "W"), ("pow", 0.3, 96, 92, "W"), ("pow", 0.45, 140, 92, "W"), ("pow", 0.6, 174, 92, "W"), ("prop", 0.75, 1, "text", 60, 8, "+ HAWKEYE", "U")],
                sfx=[(0.0, "pop"), (0.15, "pop"), (0.3, "pop"), (0.45, "bonk"), (0.6, "pop"), (0.75, "pew")]),
 "처음엔": dict(bg="bg_forest", a=[[(0, 120, G, "thr_smash!")], [(0, 50, G, "cap_block")]], fx=[("pow", 0.35, 100, 60, "W"), ("prop", 0.35, 0.8, "shock", 100, 80)], sfx=[(0.35, "clang")]),
 "뉴욕을": dict(bg="bg_nyc", a=[[(0, 0, G, "cap_block"), (0.5, 0, G, "cap_hero")], [(0, 60, 10, "fly:irn_fly")], [(0, 120, G, "chi_s!"), (0.4, 130, G, "tum:chi_dizzy"), (0.6, 136, G, "chi_dizzy!")]],
                fx=[("proj", 0.2, 0.4, 70, 66, 124, 66, "shield_spin", 6), ("pow", 0.4, 128, 70), ("stars", 0.6, 1, 156, 50), ("prop", 0, 1, "jetflame", 70, 72)], sfx=[(0.4, "bonk"), (0.5, "clang")]),
 "크르릉": dict(bg="bg_nycsky", a=[[(0, 20, HY, "hlk_t~"), (0.5, 20, HY, "hlk_u~")]], fx=[("prop", 0, 0.6, "whale", 100, 30, 0), ("pow", 0.6, 110, 34, "f"), ("stars", 0.65, 1, 130, 30)], sfx=[(0.6, "bonk")]),
 "과학 한": dict(bg="bg_river", a=[[(0, 20, 30, "jet_s"), (0.3, 20, 10, "fly:jet_u"), (1, 130, 4, "fly:jet_u")]], fx=[("prop", 0, 1, "text", 70, 14, "SCIENCE", "f"), ("prop", 0.3, 1, "jetflame", 30, 52)], sfx=[(0.0, "ting"), (0.3, "power")]),
 "전체 이야기는": dict(bg="bg_nyc", a=[[(0, 0, G, "cap_hero")], [(0, 46, G, "irn_u")], [(0, 92, G, "thr_u")], [(0, 138, G, "wid_u")]], fx=[("text", 0.2, 1, 70, 14, "AVENGERS!", "f")], sfx=[(0.2, "ting")]),
}

def cuts(ep):
    """문장마다 한 컷. 장면이 정해지지 않은 문장(쉼표로 나뉜 뒷부분 등)은 앞 컷에 붙인다."""
    out = []
    for s in ep.S:
        key = next((k for k in BY_START if s[3].startswith(k)), None)
        if out and key is None: out[-1]["b"] = s[2]; out[-1]["s"].append(s)
        else: out.append({"sc": s[0], "a": s[1], "b": s[2], "s": [s], "key": key})
    out[0]["a"] = 0.0
    for i in range(len(out) - 1): out[i]["b"] = out[i + 1]["a"]
    out[-1]["b"] = ep.dur
    return out

class Short(E.Episode):
    def __init__(self):
        rec = os.path.join(E.ROOT, "recordings", "marvel-04-short")
        voice = next(f for f in os.listdir(rec) if f.endswith(".wav"))
        super().__init__(rec="marvel-04-short", voice=voice, out="엉뚱한동화극장_마블 쇼츠 04 어벤져스.mp4", layout="short", specs=[],
                         label="엉뚱한 동화극장 · 전체 이야기는 긴 영상에서",
                         title=[(92, [("어벤져스 둠스데이", "#7CFC4A")]), (80, [("보기 전 ", "#FF3B3B"), ("마블 예습!", "#FFFFFF")]), (84, [("4탄 어벤져스 1분 요약", "#FFE033")])],
                         keywords=["둠스데이", "마블 예습", "네 번째", "어벤져스", "로키", "파란 상자", "커다란 문", "나의 것", "닉 퓨리", "아이언맨", "캡틴 아메리카", "토르", "헐크",
                                   "블랙 위도우", "호크아이", "하나가", "우주 군대", "혼내 준다", "과학 한 스푼", "제트 슈트", "긴 영상"], cuts=cuts)
        self.specs = [BY_START[c["key"]] for c in self.cuts]

if __name__ == "__main__":
    ep = Short()
    if "--crop34" in sys.argv:                   # 유튜브 채널 그리드 3:4 크롭(y 240~1680)에서 제목 윗줄이 안 잘리는지
        od = os.environ.get("OUTDIR", "."); os.makedirs(od, exist_ok=True)
        for t in sys.argv[sys.argv.index("--crop34") + 1:]:
            f = ep.frame(float(t)); f.crop((0, E.CROP34[0], 1080, E.CROP34[1])).save(os.path.join(od, f"crop34_{t}.png")); f.save(os.path.join(od, f"full_{t}.png"))
        sys.exit()
    E.main(ep)
