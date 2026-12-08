"""11편 비명 사전·사후 검사 (scream_scan_08.py 와 같고, 고음 기준만 --hz 로 바꿀 수 있다. 11편 기본 250Hz). 전체 오디오를 10ms 단위로 훑어 세 가지를 찾는다.
  1) high-HZ   : HZ(기본 250)Hz 이상 고음(주기성 0.65 이상 = 분명한 목소리)이 0.12초 이상 이어지고, 평소 크기보다 +6dB 이상 큰 곳
                 (말끝이 작아지며 떨리는 소리는 주기성이 낮아 옥타브를 잘못 잡으므로 뺀다)
  2) db-jump   : 40ms 창 소리 크기가 앞 3초 '말하는 부분'(무음 제외) 중앙값보다 +12dB 이상, 평소보다 +10dB 이상 커진 곳
  3) excl      : 대사 글자에 느낌표(!)로 끝나는 짧은 감탄사("와!", "으악!" 처럼 6자 이하)가 있는 곳 → 그 시간의 고음·크기도 함께 적는다
세 가지 중 2개 이상이 겹치거나, high-300 이 그 목소리 평소 음높이의 1.8배 이상이면 SCREAM 으로 본다.
    python3 animation/marvel/scream_scan_11.py <wav 또는 mp4> <timeline.json> [--offset 초] [--hz 250] [--json 결과.json]
영상(mp4)을 넣으면 소리만 뽑아 검사한다 (사후 검사). --offset 은 쇼츠처럼 중간부터 자른 영상의 시작 시각.
"""
import json, re, subprocess, sys
import numpy as np

SR = 16000
def load(p):
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", p, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True).stdout
    return np.frombuffer(r, np.int16).astype(np.float32) / 32768

def analyze(a, hop=0.01, win=0.04, fmin=70, fmax=800):
    H, W = int(hop * SR), int(win * SR); n = (len(a) - W) // H
    idx = np.arange(n)[:, None] * H + np.arange(W)[None, :]
    fr = a[idx]; fr = fr - fr.mean(1, keepdims=True)
    rms = np.sqrt((fr ** 2).mean(1)); db = 20 * np.log10(rms + 1e-9)
    f0 = np.zeros(n); conf = np.zeros(n); lo, hi = int(SR / fmax), int(SR / fmin)
    sel = np.where(rms > 0.01)[0]
    for s in range(0, len(sel), 4000):
        ii = sel[s:s + 4000]; x = fr[ii] * np.hanning(W)
        F = np.fft.rfft(x, 2 * W); ac = np.fft.irfft(F * np.conj(F))[:, :W]; ac = ac / (ac[:, :1] + 1e-12)
        seg = ac[:, lo:hi]; k = seg.argmax(1); pk = seg.max(1)
        f = SR / (lo + k); f[pk < 0.5] = 0; f0[ii] = f; conf[ii] = pk
    return f0, db, conf

def sentences(text):
    return [p.strip() for p in re.findall(r"[^.!?~]+[.!?~]*", text) if p.strip()]

def runs(mask, minlen, gap=4):
    out, i = [], 0
    while i < len(mask):
        if mask[i]:
            j = i
            while j < len(mask) and mask[j:j + gap].any(): j += 1
            if j - i >= minlen: out.append((i, j))
            i = j
        else: i += 1
    return out

def main(wav, tl_path, offset=0.0, hz=250):
    a = load(wav); tl = json.load(open(tl_path, encoding="utf-8"))
    f0, db, conf = analyze(a); t = np.arange(len(f0)) * 0.01 + 0.02 + offset
    ref = float(np.median(db[db > -40]))
    voice = np.array([""] * len(t), dtype=object)
    for sc in tl["scenes"]:
        for l in sc["lines"]: voice[(t >= l["start"]) & (t < l["end"])] = l["voice"]
    med = {v: float(np.median(f0[(voice == v) & (f0 > 0)])) for v in set(voice) if v and ((voice == v) & (f0 > 0)).sum() > 50}
    hits = []
    # 1) hz 이상 고음
    for i, j in runs((f0 >= hz) & (conf >= 0.65) & (db - ref >= 6), 12):
        k = i + int(np.argmax(db[i:j])); v = voice[k]; fm = float(np.median(f0[i:j][f0[i:j] > 0]))
        hits.append(dict(kind=f"high-{hz}", t0=round(t[i], 2), t1=round(t[j - 1], 2), voice=v, f0=round(fm), ratio=round(fm / med.get(v, 1e9), 2), over=round(float(db[i:j].max() - ref), 1)))
    # 2) dB 급등 (앞 3초 말하는 부분 중앙값 대비; 무음→말 시작은 세지 않는다)
    sp = db > ref - 12; base = np.full(len(db), ref)
    for i in range(len(db)):
        w = db[max(0, i - 300):i][sp[max(0, i - 300):i]]
        if len(w) > 30: base[i] = np.median(w)
    for i, j in runs((db - base >= 12) & (db - ref >= 10), 3, gap=2):
        k = i + int(np.argmax(db[i:j]))
        hits.append(dict(kind="db-jump", t0=round(t[i], 2), t1=round(t[j - 1], 2), voice=voice[k], jump=round(float(db[k] - base[k]), 1), over=round(float(db[k] - ref), 1)))
    # 3) 느낌표 감탄사
    for sc in tl["scenes"]:
        for l in sc["lines"]:
            ps = sentences(l["text"]); tot = sum(len(p) for p in ps); c = 0
            for p in ps:
                a0 = l["start"] + (l["end"] - l["start"]) * c / tot; c += len(p); a1 = l["start"] + (l["end"] - l["start"]) * c / tot
                if p.endswith("!") and len(re.sub(r"[\s!,]", "", p)) <= 6:
                    m = (t >= a0) & (t < a1); fm = float(np.median(f0[m][f0[m] > 0])) if (m & (f0 > 0)).any() else 0
                    hits.append(dict(kind="excl", t0=round(a0, 2), t1=round(a1, 2), voice=l["voice"], text=p, f0=round(fm), over=round(float(db[m].max() - ref), 1) if m.any() else None))
    hits.sort(key=lambda h: h["t0"])
    # 판정: 겹치는 종류 2개 이상, 또는 평소 음높이의 1.8배 이상 고음
    for h in hits:
        kinds = {g["kind"] for g in hits if g["t0"] <= h["t1"] + 0.1 and h["t0"] <= g["t1"] + 0.1}
        h["scream"] = len(kinds) >= 2 or (h["kind"].startswith("high-") and h["ratio"] >= 1.8)
    return dict(ref_db=round(ref, 1), voice_median_f0={k: round(v) for k, v in med.items()}, hits=hits, screams=[h for h in hits if h["scream"]])

if __name__ == "__main__":
    a = sys.argv; off = float(a[a.index("--offset") + 1]) if "--offset" in a else 0.0
    hz = float(a[a.index("--hz") + 1]) if "--hz" in a else 250; o = main(a[1], a[2], off, int(hz))
    print("ref_db", o["ref_db"], "median_f0", o["voice_median_f0"])
    for h in o["hits"]: print(("SCREAM " if h["scream"] else "       ") + json.dumps(h, ensure_ascii=False))
    print(f"total hits {len(o['hits'])}, screams {len(o['screams'])}")
    if "--json" in a: json.dump(o, open(a[a.index("--json") + 1], "w"), ensure_ascii=False, indent=1)
