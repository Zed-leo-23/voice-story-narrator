"""12편 영상용 목소리 사본 marvel12_voice_soft.wav 만들기 (9편 calm_fix_09.py 와 같은 방법) (새 녹음 없음, 원본 full_story.wav 는 그대로).
scream_scan_12.py(250Hz 기준) 와 YIN 음높이 확인으로 찾은 음절만, 같은 녹음 안 같은 목소리의 바로 앞뒤 차분한 음절 수준으로 바꿔 끼운다.
  - 음량: 그 음절을 같은 목소리 주변 ±3초 차분한 음절(75% 백분위) + 2dB 를 넘지 않게 (10ms 단위, 20ms 경사)
  - 음높이: 250Hz 넘게 치솟은 음절은 같은 목소리 평소 높이로 내린다 (rubberband, 길이·발음 그대로)
  - 이음매: 앞뒤 20ms 크로스페이드 → 길이가 그대로라 timeline.json·자막·입모양 시간이 바뀌지 않는다
같은 목소리가 같은 말을 차분하게 한 다른 곳이 녹음에 없어서, 그 음절 자체를 주변 음절에 맞춘다.
  - 도그풀 '멍멍! 왈왈!' (dole): 전체가 약 558Hz 고음 → 0.40배(약 235Hz) + 주변 해설 수준 음량
  - 데드풀 '꼬맹이라니!' (owner): 끝 음절이 266Hz 까지 → 0.9배 (데드풀 평소 약 225Hz)
  - 해설 '술집에서'(208.0s)·'브레이브 뉴 월드!'(573.5s): 고음은 아니지만 +16dB 갑자기 커짐 → 음량만 주변 수준으로
usage: python3 scripts/calm_fix_12.py   → recordings/marvel-12/marvel12_voice_soft.wav (+ calm_fix_12.json)
"""
import os, sys, json, wave, subprocess, tempfile
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); REC = os.path.join(ROOT, "recordings", "marvel-12")
SRC, DST = os.path.join(REC, "full_story.wav"), os.path.join(REC, "marvel12_voice_soft.wav")
# (시작, 끝, 목소리, 낱말, 음높이 비율 또는 None) — 시작·끝은 음절 경계(무음 사이)
FIX = [(208.00, 208.45, "reviewer", "술(집에서)", None),
       (314.10, 315.80, "dole", "멍멍! 왈왈!", 0.40),
       (450.95, 452.02, "owner", "꼬맹이라니!", 0.90),
       (573.45, 574.36, "reviewer", "(브레이브 뉴) 월드!", None)]

with wave.open(SRC) as w: prm = w.getparams(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
SR = prm.framerate; tl = json.load(open(os.path.join(REC, "timeline.json"), encoding="utf-8"))
def db40(a, t0, t1):
    H, W = int(0.01 * SR), int(0.04 * SR); i0, i1 = int(t0 * SR), int(t1 * SR)
    return np.array([20 * np.log10(np.sqrt(np.mean(a[i:i + W] ** 2)) + 1e-9) for i in range(i0, i1 - W, H)])
def calm_level(voice, t0, t1):
    segs = [(l["start"], l["end"]) for sc in tl["scenes"] for l in sc["lines"] if l["voice"] == voice and l["end"] > t0 - 3 and l["start"] < t1 + 3]
    segs = [(a, b) for a, b in segs if b - a > (t1 - t0) + 0.4] or \
           [(l["start"], l["end"]) for sc in tl["scenes"] for l in sc["lines"] if l["end"] > t0 - 3 and l["start"] < t1 + 3]   # 같은 목소리가 주변에 없으면 (도그풀) 바로 앞뒤 해설 수준
    v = []
    for a, b in segs:
        for lo, hi in ((max(a, t0 - 3), min(b, t0 - 0.05)), (max(a, t1 + 0.05), min(b, t1 + 3))):
            if hi - lo > 0.1: d = db40(x, lo, hi); v += list(d[d > -45])
    return float(np.percentile(v, 75)) + 2
def pitch(seg, ratio):
    d = tempfile.mkdtemp(); a, b = os.path.join(d, "a.wav"), os.path.join(d, "b.wav")
    with wave.open(a, "wb") as w: w.setparams(prm); w.writeframes((np.clip(seg, -1, 1) * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", a, "-af", f"rubberband=pitch={ratio}:formant=preserved", "-ar", str(SR), "-ac", "1", b], check=True)
    with wave.open(b) as w: y = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    return np.pad(y, (0, max(0, len(seg) - len(y))))[: len(seg)]

y = x.copy(); rep = []
for t0, t1, voice, word, ratio in FIX:
    i0, i1 = int(t0 * SR), int(t1 * SR); before = float(db40(x, t0, t1).max())
    if ratio:                                          # 음높이를 주변 음절 높이로 (앞뒤 20ms 크로스페이드)
        m = int(0.03 * SR); seg = pitch(y[i0 - m:i1 + m], ratio); f = int(0.02 * SR); r = np.linspace(0, 1, f)
        seg[:f] = y[i0 - m:i0 - m + f] * (1 - r) + seg[:f] * r; seg[-f:] = seg[-f:] * (1 - r) + y[i1 + m - f:i1 + m] * r
        y[i0 - m:i1 + m] = seg
    tgt = calm_level(voice, t0, t1)
    H = int(0.01 * SR); d = db40(y, t0 - 0.02, t1 + 0.02); g = np.minimum(0, tgt - d)
    g = np.array([g[max(0, k - 2):k + 3].min() for k in range(len(g))]); g = np.convolve(g, np.ones(3) / 3, "same")   # 20ms 경사
    tt = np.arange(len(g)) * H + int((t0 - 0.02) * SR) + int(0.02 * SR)
    idx = np.arange(int((t0 - 0.02) * SR), int((t1 + 0.02) * SR)); gl = 10 ** (np.interp(idx, tt, g, left=0, right=0) / 20)
    y[idx] *= gl
    rep.append(dict(t0=t0, t1=t1, voice=voice, word=word, pitch_ratio=ratio, peak_before_dbfs=round(before, 1), calm_target_dbfs=round(tgt, 1),
                    peak_after_dbfs=round(float(db40(y, t0, t1).max()), 1)))
with wave.open(DST, "wb") as w: w.setparams(prm); w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
json.dump(rep, open(os.path.join(REC, "calm_fix_12.json"), "w"), ensure_ascii=False, indent=1)
for r in rep: print(r)
print("->", os.path.relpath(DST, ROOT), "길이 같음:", len(y) == len(x))
