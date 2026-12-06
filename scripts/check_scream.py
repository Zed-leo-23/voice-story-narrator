"""녹음에서 비명처럼 높은 소리(한 옥타브 이상 높은 음, 0.15초 이상)와 짧은 큰 소리(40ms 창 +16dB)를 찾는다.
check_loud.py(0.2초 창)가 놓치는 짧은 "와!" 같은 소리용. 4편 10:58 "와!"(457Hz, 평소 132Hz)로 기준을 맞췄다.
usage: python3 scripts/check_scream.py <wav> <timeline.json>
"""
import sys, json, subprocess, numpy as np
SR = 16000
def load(p):
    r = subprocess.run(["ffmpeg","-loglevel","error","-i",p,"-ac","1","-ar",str(SR),"-f","s16le","-"],capture_output=True).stdout
    return np.frombuffer(r,np.int16).astype(np.float32)/32768
def analyze(a, hop=0.01, win=0.04, fmin=70, fmax=700):
    H, W = int(hop*SR), int(win*SR); n = (len(a)-W)//H
    idx = np.arange(n)[:,None]*H + np.arange(W)[None,:]
    fr = a[idx]; fr = fr - fr.mean(1, keepdims=True)
    rms = np.sqrt((fr**2).mean(1)); db = 20*np.log10(rms+1e-9)
    f0 = np.zeros(n); lo, hi = int(SR/fmax), int(SR/fmin)
    sel = np.where(rms > 0.01)[0]
    for s in range(0, len(sel), 4000):
        ii = sel[s:s+4000]; x = fr[ii]*np.hanning(W)
        F = np.fft.rfft(x, 2*W); ac = np.fft.irfft(F*np.conj(F))[:, :W]
        ac = ac / (ac[:, :1] + 1e-12)
        seg = ac[:, lo:hi]; k = seg.argmax(1); pk = seg.max(1)
        f = SR/(lo+k); f[pk < 0.5] = 0; f0[ii] = f
    return f0, db
def main(wav, tl_path, out_json=None):
    a = load(wav); tl = json.load(open(tl_path, encoding="utf-8"))
    f0, db = analyze(a); t = np.arange(len(f0))*0.01 + 0.02
    ref_db = np.median(db[db > -40])
    voice = np.array([""]*len(t), dtype=object)
    for sc in tl["scenes"]:
        for l in sc["lines"]:
            m = (t >= l["start"]) & (t < l["end"]); voice[m] = l["voice"]
    med = {v: float(np.median(f0[(voice == v) & (f0 > 0)])) for v in set(voice) if v and ((voice == v) & (f0 > 0)).sum() > 50}
    ratio = np.array([f0[i]/med.get(voice[i], 1e9) if f0[i] > 0 and voice[i] in med else 0 for i in range(len(f0))])
    hi_pitch = ratio >= 2.0          # 한 옥타브 이상 (+12반음)
    loud = db - ref_db >= 16         # 짧은 창(40ms) 기준 큰 소리
    hits = []
    for name, mask, minlen in (("high-pitch", hi_pitch & (db - ref_db >= 6), 15), ("loud-peak", loud, 8)):
        i = 0
        while i < len(mask):
            if mask[i]:
                j = i
                while j < len(mask) and mask[j:j+4].any(): j += 1
                if j - i >= minlen:
                    k = i + int(np.argmax(db[i:j]))
                    hits.append(dict(kind=name, t0=round(t[i],2), t1=round(t[j-1],2), voice=voice[k], f0=round(float(np.median(f0[i:j][f0[i:j]>0])) if (f0[i:j]>0).any() else 0),
                                     f0_ratio=round(float(np.max(ratio[i:j])),2), peak_over=round(float(db[i:j].max()-ref_db),1)))
                i = j
            else: i += 1
    out = dict(voice_median_f0=med, ref_db=round(float(ref_db),1), hits=sorted(hits, key=lambda h: h["t0"]))
    if out_json: json.dump(out, open(out_json, "w"), ensure_ascii=False, indent=1)
    return out
if __name__ == "__main__":
    o = main(*sys.argv[1:4]); print(json.dumps(o["voice_median_f0"]), o["ref_db"])
    for h in o["hits"]: print(h)
