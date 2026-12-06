"""녹음에서 갑자기 커지는 곳(외침)을 찾는다.
usage: python3 scripts/check_loud.py <wav> [timeline.json]
기준: 0.2초 창 음량이 그 녹음의 평소 말소리(중앙값)보다 +14.3dB 이상이면 표시.
(완성된 녹음 50여 개 기준, 평범한 말은 99.9%가 +13dB 이하. 귀 아픈 곳은 +15~+23dB였다.)
"""
import sys, json, subprocess, numpy as np

SR, THRESH = 16000, 14.3

def main(wav, tl_path=None):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", wav, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    W, H = int(0.2 * SR), int(0.05 * SR); n = (len(a) - W) // H
    sq = np.cumsum(np.r_[0, a.astype(np.float64) ** 2]); db = 10 * np.log10((sq[np.arange(n) * H + W] - sq[np.arange(n) * H]) / W + 1e-12)
    over = db - np.median(db[db > -40])
    tl = json.load(open(tl_path, encoding="utf-8")) if tl_path else None
    used, hits = [], []
    for k in np.argsort(-over):
        if over[k] < THRESH: break
        if any(abs(k - u) < 40 for u in used): continue
        used.append(k); t = k * 0.05 + 0.1
        line = next((l for sc in tl["scenes"] for l in sc["lines"] if l["start"] - 0.3 <= t <= l["end"] + 0.3), None) if tl else None
        hits.append((t, float(over[k]), line))
    for t, o, line in sorted(hits):
        print(f"{int(t // 60)}:{t % 60:04.1f}  +{o:.1f}dB  " + (f"[{line['voice']}] {line['text'][:60]}" if line else ""))
    print(f"{len(hits)} loud spot(s) (>= +{THRESH}dB)")
    return len(hits)

if __name__ == "__main__":
    sys.exit(1 if main(*sys.argv[1:3]) else 0)
