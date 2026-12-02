"""3편 긴 영상 (16:9, 1920x1080, 30fps): 1·2편 긴 영상과 같은 틀(make_short.py "long" 레이아웃)로 그림·자막을 만들고,
소리는 action_03.py 의 만화 효과음 + 배경음악 덕킹으로 새로 섞는다. 카메라 고정 — 줌·팬·흔들림·플래시·휘프 없음.

    python3 animation/marvel/long_03.py animation/marvel/long-03.json
"""
import json, os, subprocess, sys, tempfile, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "scripts")); sys.path.insert(0, HERE)
import make_short
_argv = sys.argv; sys.argv = [sys.argv[0]]
import action_03 as A          # 효과음 함수 (clang, ting, bonk, pew, boing, pop, power)
sys.argv = _argv
from PIL import Image

PLAN_PATH = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "long-03.json")
PLAN = json.load(open(PLAN_PATH, encoding="utf-8"))
REC = os.path.join(ROOT, "recordings", PLAN["story"])
SR = 44100

def main():
    if "--audio-only" not in sys.argv:
        make_short.main(PLAN_PATH)                                       # 그림 + 자막 + 라벨 (+ 원래 나레이션)
    video = os.path.join(REC, PLAN["out"])
    shots = json.load(open(os.path.join(REC, PLAN["shots_out"]), encoding="utf-8"))
    voice_wav = [os.path.join(REC, f) for f in os.listdir(REC) if f.endswith(".wav")][0]
    dur = json.load(open(os.path.join(REC, "timeline.json"), encoding="utf-8"))["duration"]
    def load(path, extra=()):
        tmp = tempfile.mktemp(suffix=".wav")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *extra, "-i", path, "-ac", "1", "-ar", str(SR), "-t", f"{dur:.3f}", tmp], check=True)
        with wave.open(tmp) as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        os.remove(tmp); return a
    voice = load(voice_wav); n = len(voice)
    bgm = load(A.BGM, ("-stream_loop", "-1")); bgm = np.pad(bgm, (0, max(0, n - len(bgm))))[:n]
    sfx = np.zeros(n)
    for a, b, g in shots:                                              # 장면 그림의 액션 프레임마다, 루프가 돌 때마다
        name = os.path.splitext(os.path.basename(g))[0]
        ev = PLAN["events"].get(name)
        if not ev: continue
        im = Image.open(os.path.join(HERE, g)); ds = []
        for i in range(im.n_frames): im.seek(i); ds.append(im.info.get("duration", 83) / 1000)
        loop = sum(ds)
        for f, kind in ev:
            at = a + sum(ds[:f])
            while at < b - 0.05:
                fn, gain = A.SFX[kind]; s = fn() * gain; i = int(at * SR)
                sfx[i:i + len(s)] += s[: n - i]; at += loop
    blk = SR // 100; nb = n // blk                                     # 덕킹 -12dB
    rms = np.sqrt(np.mean(voice[: nb * blk].reshape(nb, blk) ** 2, axis=1)); on = rms > 0.012
    gg = np.ones(nb); cur = 1.0
    for i in range(nb):
        tgt = 10 ** (-12 / 20) if on[i] else 1.0; cur += (tgt - cur) * (0.5 if tgt < cur else 0.04); gg[i] = cur
    gain = np.interp(np.arange(n), np.arange(nb) * blk + blk / 2, gg)
    out = voice / np.max(np.abs(voice)) * 0.9 + (bgm * 0.22 + sfx * 0.5) * gain * 0.5
    out = np.tanh(out * 1.05) / np.tanh(1.05); out *= 10 ** (-1.8 / 20) / np.max(np.abs(out))   # AAC 뒤에도 -1.5 아래
    mix = os.path.join(REC, "_mix_long03.wav")
    with wave.open(mix, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
    final = os.path.join(REC, PLAN["final"])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-i", mix, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", f"{dur:.3f}", final], check=True)
    os.remove(mix)
    print(final)

if __name__ == "__main__":
    main()
