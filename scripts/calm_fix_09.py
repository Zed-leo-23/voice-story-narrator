"""9편 영상용 목소리 사본 marvel09_voice_soft.wav 만들기 (새 녹음 없음, 원본 full_story.wav 는 그대로).
scream_scan_09.py 가 찾은 비명 음절만, 같은 녹음 안 같은 목소리의 바로 앞뒤 차분한 음절 수준으로 바꿔 끼운다.
  - 음량: 그 음절을 같은 목소리 주변 ±3초 차분한 음절(75% 백분위) + 2dB 를 넘지 않게 (10ms 단위, 20ms 경사)
  - 음높이: 300Hz 넘게 치솟은 음절은 같은 줄 뒤 음절(약 225Hz) 높이로 내린다 (rubberband, 길이·발음 그대로)
  - 이음매: 앞뒤 20ms 크로스페이드 → 길이가 그대로라 timeline.json·자막·입모양 시간이 바뀌지 않는다
같은 목소리가 같은 말을 차분하게 한 다른 곳이 녹음에 없어서(고블린 '버려야', 문어 박사 '파커', 해설 '펑'), 그 음절 자체를 주변 음절에 맞춘다.
usage: python3 scripts/calm_fix_09.py   → recordings/marvel-09/marvel09_voice_soft.wav (+ calm_fix_09.json)
"""
import os, sys, json, wave, subprocess, tempfile
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); REC = os.path.join(ROOT, "recordings", "marvel-09")
SRC, DST = os.path.join(REC, "full_story.wav"), os.path.join(REC, "marvel09_voice_soft.wav")
# (시작, 끝, 목소리, 낱말, 음높이 비율 또는 None) — 시작·끝은 음절 경계(무음 사이)
FIX = [(173.36, 173.58, "reviewer", "펑!", None),
       (209.93, 210.18, "아빠", "파(커!)", None),
       (210.32, 210.60, "아빠", "커!", 0.56),
       (342.55, 343.03, "devil", "버려야", None)]

with wave.open(SRC) as w: prm = w.getparams(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
SR = prm.framerate; tl = json.load(open(os.path.join(REC, "timeline.json"), encoding="utf-8"))
def db40(a, t0, t1):
    H, W = int(0.01 * SR), int(0.04 * SR); i0, i1 = int(t0 * SR), int(t1 * SR)
    return np.array([20 * np.log10(np.sqrt(np.mean(a[i:i + W] ** 2)) + 1e-9) for i in range(i0, i1 - W, H)])
def calm_level(voice, t0, t1):
    segs = [(l["start"], l["end"]) for sc in tl["scenes"] for l in sc["lines"] if l["voice"] == voice and l["end"] > t0 - 3 and l["start"] < t1 + 3]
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
json.dump(rep, open(os.path.join(REC, "calm_fix_09.json"), "w"), ensure_ascii=False, indent=1)
for r in rep: print(r)
print("->", os.path.relpath(DST, ROOT), "길이 같음:", len(y) == len(x))
