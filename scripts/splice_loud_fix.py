"""큰 소리 대사 4곳(mouse-groom, goblin-hazelnut, minecraft-theater x2)을 story-fix-loud-lines 재녹음으로 바꿔 끼운다.
usage: python3 scripts/splice_loud_fix.py <tales_dir> <out_dir>
  <tales_dir>/story-<이름>/full_story.wav (+timeline.json) 와 <tales_dir>/story-fix-loud-lines/ 를 미리 내려받아 둔다.
"""
import sys, os, json, subprocess, numpy as np, wave

SR = 24000
TALES, OUT = sys.argv[1], sys.argv[2]
FIX = os.path.join(TALES, "story-fix-loud-lines")
# (story, take scene numbers in fix recording, original span start/end in seconds = speech between silences)
JOBS = [
    ("mouse-groom", [1, 2, 3], 70.24, 74.26),
    ("goblin-hazelnut", [4, 5, 6], 272.58, 275.44),
    ("minecraft-theater", [7, 8, 9], 269.40, 270.76),
    ("minecraft-theater", [10, 11, 12], 663.64, 665.40),
]

def read(p):
    with wave.open(p) as w:
        assert w.getframerate() == SR and w.getnchannels() == 1 and w.getsampwidth() == 2
        return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768

def write(p, a):
    with wave.open(p, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes())

def level(a):
    f = int(0.02 * SR); n = len(a) // f
    return float(np.percentile(np.sqrt((a[: n * f].reshape(n, f) ** 2).mean(1)), 90))

def shout_db(a):
    w, h = int(0.2 * SR), int(0.01 * SR); sq = np.concatenate([[0.0], np.cumsum(a.astype(np.float64) ** 2)])
    idx = np.arange((len(a) - w) // h + 1) * h; env = np.sqrt((sq[idx + w] - sq[idx]) / w)
    return float(20 * np.log10(env.max() / level(a)))

def trim(a, thr_db=-45, keep=0.03):
    f = int(0.02 * SR); n = len(a) // f
    db = 20 * np.log10(np.sqrt((a[: n * f].reshape(n, f) ** 2).mean(1)) + 1e-9); on = np.where(db > thr_db)[0]
    s = max(0, on[0] * f - int(keep * SR)); e = min(len(a), (on[-1] + 1) * f + int(keep * SR))
    return a[s:e]

fix = read(os.path.join(FIX, "full_story.wav")); ftl = json.load(open(os.path.join(FIX, "timeline.json"), encoding="utf-8"))
takes = {sc["scene"]: fix[int(sc["start"] * SR): int(sc["end"] * SR)] for sc in ftl["scenes"]}

report = []; cur = {}
for story, scenes, t0, t1 in sorted(JOBS, key=lambda j: (j[0], -j[2])):     # later spans first so earlier times stay valid
    if story not in cur:
        cur[story] = read(os.path.join(TALES, f"story-{story}", "full_story.wav"))
    a = cur[story]; s0, s1 = int(t0 * SR), int(t1 * SR)
    ctx = np.concatenate([a[max(0, s0 - 4 * SR): s0], a[s1: s1 + 4 * SR]])
    cands = [(shout_db(trim(takes[k])), k, trim(takes[k])) for k in scenes]
    sd, k, tk = min(cands, key=lambda c: c[0])
    tk = tk * (level(ctx) / level(tk))                   # match the surrounding speech level
    fd = int(0.01 * SR); tk = tk.copy(); tk[:fd] *= np.linspace(0, 1, fd); tk[-fd:] *= np.linspace(1, 0, fd)
    old = a[s0:s1]
    cur[story] = np.concatenate([a[:s0], tk, a[s1:]])
    delta = (len(tk) - len(old)) / SR
    report.append(dict(story=story, span=[t0, t1], take=k, takes_shout_db=[round(c[0], 1) for c in cands],
                       old_shout_db=round(shout_db(np.concatenate([a[s0 - 2 * SR:s0], old, a[s1:s1 + 2 * SR]])), 1),
                       new_len=round(len(tk) / SR, 2), old_len=round(len(old) / SR, 2), delta=round(delta, 3)))
    tlp = os.path.join(TALES, f"story-{story}", "timeline.json")
    key = f"tl_{story}"
    if os.path.exists(tlp):
        tl = cur.get(key) or json.load(open(tlp, encoding="utf-8"))
        def sh(x): return round(x + delta, 3) if x >= t1 - 1e-3 else x
        for sc in tl["scenes"]:
            sc["start"], sc["end"] = sh(sc["start"]), sh(sc["end"])
            for l in sc["lines"]:
                l["start"], l["end"] = sh(l["start"]), sh(l["end"])
        tl["duration"] = round(tl["duration"] + delta, 3); cur[key] = tl

os.makedirs(OUT, exist_ok=True)
for story in {j[0] for j in JOBS}:
    d = os.path.join(OUT, f"story-{story}"); os.makedirs(d, exist_ok=True)
    write(os.path.join(d, "full_story.wav"), cur[story])
    if f"tl_{story}" in cur:
        json.dump(cur[f"tl_{story}"], open(os.path.join(d, "timeline.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(report, ensure_ascii=False, indent=1))
