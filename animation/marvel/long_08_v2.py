"""마블 예습 8편 본편 v2 — 자막 오타만 고친 판. 녹음 오디오·88컷·그림은 long_08.py 와 똑같다.
  고친 곳: 컷 81 트레버 대사 자막 '구로니까아' → '그러니까아' (녹음은 원래 발음 그대로, 재녹음 없음)
원본 marvel08_full.mp4 는 덮어쓰지 않고 marvel08_full_v2.mp4 로 따로 만든다 (바뀐 컷 1개만 다시 그림, 나머지는 캐시).
    python3 animation/marvel/long_08_v2.py [--frames t ...]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import long_08
from long_08 import E, EP

FIX = [("구로니까아", "그러니까아")]
changed = []
for i, s in enumerate(EP.S):          # 컷들은 같은 문장 리스트를 함께 쓰므로 제자리에서 고치면 컷 자막도 바뀐다
    for a, b in FIX:
        if a in s[3]: s[3] = s[3].replace(a, b); changed.append(i)
assert changed, "오타 문장을 찾지 못함"
EP.out = os.path.join(EP.rec, "marvel08_full_v2.mp4")

if __name__ == "__main__":
    print("fixed sentences", changed, [EP.S[i][3] for i in changed])
    E.main(EP)
