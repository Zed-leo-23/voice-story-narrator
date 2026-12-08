"""11편 음성 보정: 비명 사전 검사(scream_scan_11.py, 250Hz) 결과 고음 0건, 다만 마지막 외침 '와칸다, 포에버!'(475.25~476.60s)가
감탄사+dB 급등으로 잡혀서 그 구간만 -5dB 로 차분하게 낮춘다 (음높이·말은 그대로, 재녹음 없음, 앞뒤 40ms 부드럽게).
    python3 animation/marvel/calm_11.py  → recordings/marvel-11/full_story_calm.wav
"""
import os, wave, numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "recordings", "marvel-11", "full_story.wav"); DST = SRC.replace(".wav", "_calm.wav")
FIX = [(475.25, 476.60, -5.0)]
with wave.open(SRC) as w: p = w.getparams(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
sr = p.framerate; g = np.ones(len(x)); r = int(0.04 * sr)
for t0, t1, db in FIX:
    i0, i1 = int(t0 * sr), int(t1 * sr); k = 10 ** (db / 20); g[i0:i1] = k
    g[i0 - r:i0] = np.linspace(1, k, r); g[i1:i1 + r] = np.linspace(k, 1, r)
with wave.open(DST, "wb") as w: w.setparams(p); w.writeframes(np.clip(x * g, -32768, 32767).astype(np.int16).tobytes())
print(DST)
