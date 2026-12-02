"""3편 쇼츠 (캡틴 아메리카): 고정 카메라 버전.
action_02.py 에서 줌·팬·흔들림·화면 플래시·컷 휘프를 모두 뺐다. 액션은 장면 그림(captain.px.js)의 캐릭터가 직접 움직이고,
효과음은 그 그림의 액션 프레임에 맞춰 넣는다. 컷은 바로 넘긴다.

    python3 animation/marvel/action_03.py animation/marvel/short-03.json
"""
import json, math, os, re, subprocess, sys, tempfile, wave

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from make_short import sentences

PLAN = json.load(open(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else os.path.join(HERE, "short-03.json"), encoding="utf-8"))
REC = os.path.join(ROOT, "recordings", PLAN["story"])
VOICE = os.path.join(REC, PLAN["voice"])
OUT = os.path.join(REC, PLAN["out"])
SCENES = os.path.join(HERE, "out", "scenes")
FONTS = os.path.join(ROOT, "animation", "fonts")
BGM = os.path.join(ROOT, "animation", "music", "hero_loop.wav")
W, H, FPS, SR = 1080, 1920, 30, 44100
ART = (0, 390, 1080, 1200)            # 그림 영역 (화면 높이의 62%)
SUB_Y = 1690
YEL, ORG = "#FFE033", "#FF8A1A"

tl = json.load(open(os.path.join(REC, "timeline.json"), encoding="utf-8"))
DUR = tl["duration"]
SENTS, LINES = [], []
for sc in tl["scenes"]:
    for l in sc["lines"]:
        LINES.append((l["start"], l["end"], l["text"]))
        ps = sentences(l["text"]); tot = sum(len(p) for p in ps); k = 0
        for p in ps:
            a = l["start"] + (l["end"] - l["start"]) * k / tot; k += len(p)
            SENTS.append((a, l["start"] + (l["end"] - l["start"]) * k / tot, p))

def T(word):
    for s, e, t in LINES:
        i = t.find(word)
        if i >= 0: return s + (e - s) * i / max(1, len(t))
    raise SystemExit(f"'{word}' not in narration")

SHOTS = [dict(s, t=(s["start"] if isinstance(s["start"], (int, float)) else T(s["start"]))) for s in PLAN["shots"]]
for i, s in enumerate(SHOTS): s["end"] = SHOTS[i + 1]["t"] if i + 1 < len(SHOTS) else DUR

# ---------------------------------------------------------------- 그림
_gif = {}
def gif(name):
    if name not in _gif:
        g = Image.open(os.path.join(SCENES, name + ".gif")); fr, ds = [], []
        for i in range(getattr(g, "n_frames", 1)):
            g.seek(i); fr.append(g.convert("RGB")); ds.append(g.info.get("duration", 83) / 1000)
        _gif[name] = (fr, ds)
    return _gif[name]

def gif_at(name, t):
    fr, ds = gif(name); t %= sum(ds)
    for i, d in enumerate(ds):
        if t < d: return i, fr[i]
        t -= d
    return 0, fr[0]

def edge_color(src, rows):
    a = np.asarray(src)[rows].reshape(-1, 3); v, c = np.unique(a, axis=0, return_counts=True)
    return v[c.argmax()].astype(float)

_stage = {}
def stage(name, i, src):
    """장면을 화면 폭에 맞추고 위는 하늘색, 아래는 땅색으로 이어 칠한다 (가장자리는 검정으로 스며듦). 카메라는 고정."""
    key = (name, i)
    if key not in _stage:
        sh = round(src.height * ART[2] / src.width); free = max(0, ART[3] - sh); oy = free - min(free // 2, 170)
        top, bot = edge_color(src, slice(0, 3)), edge_color(src, slice(-2, None))
        arr = np.zeros((ART[3], ART[2], 3), np.float32)
        if oy > 0: arr[:oy] = top * np.clip(np.arange(oy) / (oy * 0.75), 0, 1)[:, None, None] ** 0.8
        nb = ART[3] - oy - sh
        if nb > 0: arr[oy + sh:] = bot * np.clip(1 - np.arange(nb) / (nb * 0.8), 0, 1)[:, None, None] ** 0.8
        img = Image.fromarray(arr.astype(np.uint8)); img.paste(src.resize((ART[2], sh), Image.NEAREST), (0, oy))
        _stage[key] = img
    return _stage[key]

# ---------------------------------------------------------------- 글씨
def F(size, name="BlackHanSans-Regular.ttf"): return ImageFont.truetype(os.path.join(FONTS, name), size)

def header():
    img = Image.new("RGBA", (W, 380), (0, 0, 0, 0)); d = ImageDraw.Draw(img); y = 34
    for size, parts in PLAN["title"]:
        f = F(size); x = (W - sum(f.getlength(p) for p, _ in parts)) / 2
        for p, c in parts: d.text((x, y), p, font=f, fill=c, stroke_width=9, stroke_fill="#000000"); x += f.getlength(p)
        y += size + 18
    return img

def colored_runs(text):
    marks = []
    for kw in PLAN["keywords"]:
        for m in re.finditer(re.escape(kw), text):
            if not any(a < m.end() and m.start() < b for a, b in marks): marks.append((m.start(), m.end()))
    marks.sort(); runs, pos = [], 0
    for i, (a, b) in enumerate(marks):
        if a > pos: runs.append((text[pos:a], "#FFFFFF"))
        runs.append((text[a:b], YEL if i % 2 == 0 else ORG)); pos = b
    if pos < len(text): runs.append((text[pos:], "#FFFFFF"))
    return runs

_sub = {}
def subtitle(text):
    if text in _sub: return _sub[text]
    f = F(74); words = []
    for t, c in colored_runs(text):
        for wd in re.split(r"(\s+)", t):
            if wd: words.append((wd, c))
    lines, cur, cw = [], [], 0
    for wd, c in words:
        w = f.getlength(wd)
        if cw + w > 980 and cur and not wd.isspace(): lines.append(cur); cur, cw = [], 0
        if wd.isspace() and not cur: continue
        cur.append((wd, c)); cw += w
    if cur: lines.append(cur)
    lh = 96; img = Image.new("RGBA", (W, lh * len(lines) + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    for li, ln in enumerate(lines):
        x = (W - sum(f.getlength(wd) for wd, _ in ln)) / 2
        for wd, c in ln: d.text((x, 20 + li * lh), wd, font=f, fill=c, stroke_width=8, stroke_fill="#000000"); x += f.getlength(wd)
    _sub[text] = img
    return img

def ease_back(x, s=1.3): x -= 1; return x * x * ((s + 1) * x + s) + 1

def paste_scaled(canvas, img, cx, cy, s, alpha=1.0):
    if s != 1: img = img.resize((max(1, int(img.width * s)), max(1, int(img.height * s))), Image.BILINEAR)
    if alpha < 1: img = img.copy(); img.putalpha(img.getchannel("A").point(lambda v: int(v * alpha)))
    canvas.alpha_composite(img, (int(cx - img.width / 2), int(cy - img.height / 2)))

HEAD = header()
FOOT = Image.new("RGBA", (W, 80), (0, 0, 0, 0))
ImageDraw.Draw(FOOT).text((W / 2, 40), "엉뚱한 동화극장 · 전체 이야기는 긴 영상에서", font=F(40, "NanumGothic-ExtraBold.ttf"),
                          fill="#bbbbbb", stroke_width=4, stroke_fill="#000000", anchor="mm")

def render(fi):
    t = fi / FPS
    sh = max((s for s in SHOTS if s["t"] <= t + 1e-6), key=lambda s: s["t"])
    gi, src = gif_at(sh["scene"], t - sh["t"])
    frame = Image.new("RGBA", (W, H), "#000000")
    frame.paste(stage(sh["scene"], gi, src), (ART[0], ART[1]))          # 고정 카메라: 그대로 놓는다
    hy = -380 + 380 * ease_back(min(1, t / 0.45))                         # 상단 배너는 처음에 한 번 내려온다
    if hy > -380: frame.alpha_composite(HEAD, (0, int(hy)))
    for a, b, text in SENTS:                                              # 자막 팝 (글씨만 통통, 화면은 그대로)
        if a <= t < (b if b - a > 0.3 else a + 0.3):
            k = (t - a) / 0.15; s = 1.0 + 0.12 * math.sin(math.pi * min(1, k)) if k < 1 else 1.0
            img = subtitle(text); cy = min(SUB_Y, H - 128 - img.height / 2)
            paste_scaled(frame, img, W / 2, cy, s, min(1, 0.4 + k)); break
    frame.alpha_composite(FOOT, (0, H - 120))
    return frame.convert("RGB")

# ---------------------------------------------------------------- 소리: 만화 효과음 (휘프 없음), 리듬 BGM, 덕킹
rng = np.random.default_rng(3)
def t_(d): return np.arange(int(SR * d)) / SR
def lowpass(x, cut):
    y = np.empty_like(x); acc = 0.0; c = np.broadcast_to(cut, x.shape)
    for i in range(len(x)): acc += c[i] * (x[i] - acc); y[i] = acc
    return y
def tone(f, d, decay, kind="sine"):
    t = t_(d); ph = 2 * np.pi * np.cumsum(np.broadcast_to(f, t.shape)) / SR
    w = np.sin(ph) if kind == "sine" else np.sign(np.sin(ph)) * 0.5
    return w * np.exp(-t * decay)
def clang():   # 방패 '챙': 금속 울림 몇 개 + 짧은 타격
    t = t_(0.7); s = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) * a for f, d, a in [(1320, 6, .5), (1980, 8, .35), (2640, 11, .25), (3470, 14, .15)])
    return s + lowpass(rng.standard_normal(len(t)), 0.5) * np.exp(-t * 60) * 0.5
def ting():    # 막을 때 '팅': 높고 짧게
    t = t_(0.35); return (np.sin(2 * np.pi * 2400 * t) * 0.5 + np.sin(2 * np.pi * 3600 * t) * 0.25) * np.exp(-t * 14)
def bonk():    # 데굴데굴 '뽕': 통통한 타격
    t = t_(0.3); f = 90 + 260 * np.exp(-t * 25)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 12) + lowpass(rng.standard_normal(len(t)), 0.25) * np.exp(-t * 50) * 0.4
def pew():     # 장난감 광선 '뿅'
    t = t_(0.25); f = 1400 * np.exp(-t * 9) + 300; return tone(f, 0.25, 10, "sq") * 0.5
def boing():   # 넘어짐·폴짝 '뿅~'
    t = t_(0.4); f = 180 + 520 * t / 0.4 + 60 * np.sin(2 * np.pi * 22 * t); return tone(f, 0.4, 5) * 0.7
def pop():     # 벌떡·등장 '뽀옹'
    t = t_(0.15); f = 500 + 900 * t / 0.15; return tone(f, 0.15, 20) * 0.6
def power():   # 실험 기계가 웅~ 올라가는 소리
    t = t_(0.6); f = 220 * 2 ** (t / 0.6 * 2); return tone(f, 0.6, 1.5, "sq") * 0.25 * (t / 0.6)
SFX = {"clang": (clang, 0.9), "ting": (ting, 0.8), "bonk": (bonk, 0.9), "pew": (pew, 0.6), "boing": (boing, 0.7), "pop": (pop, 0.7), "power": (power, 0.8)}

def load_wav(path, extra=()):
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *extra, "-i", path, "-ac", "1", "-ar", str(SR), "-t", f"{DUR:.3f}", tmp], check=True)
    with wave.open(tmp) as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    os.remove(tmp); return a

def mix_audio(path):
    voice = load_wav(VOICE); n = len(voice)
    fast = tempfile.mktemp(suffix=".wav")                                   # 기존 곡을 12% 빠르고 밝게
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-stream_loop", "-1", "-i", BGM, "-af", "asetrate=32000*1.12,aresample=44100",
                    "-ac", "1", "-t", f"{DUR:.3f}", fast], check=True)
    with wave.open(fast) as w: bgm = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    os.remove(fast); bgm = np.pad(bgm, (0, max(0, n - len(bgm))))[:n]
    beat = 60 / 112; drums = np.zeros(n)                                     # 리듬: 킥 + 스네어(2·4박) + 하이햇
    kick = tone(150 * np.exp(-t_(0.25) * 20) + 45, 0.25, 9) * 0.9
    snare = lowpass(rng.standard_normal(int(SR * 0.18)), 0.6) * np.exp(-t_(0.18) * 22) * 0.35
    hat = lowpass(rng.standard_normal(int(SR * 0.04)), 0.95) * np.exp(-t_(0.04) * 90) * 0.18
    k = 0
    while k * beat < DUR:
        for at, s in [(k * beat, kick), ((k + 0.5) * beat, hat)] + ([(k * beat, snare)] if k % 2 else []):
            i = int(at * SR)
            if i < n: drums[i:i + len(s)] += s[: n - i]
        k += 1
    music = bgm * 0.30 + drums * 0.30
    sfx = np.zeros(n)
    for sh in SHOTS:                                                          # 장면 루프마다 액션 프레임에 맞춰
        fr, ds = gif(sh["scene"]); loop = sum(ds)
        for f, kind in sh["events"]:
            at = sh["t"] + sum(ds[:f])
            while at < sh["end"] - 0.05:
                fn, g = SFX[kind]; s = fn() * g; i = int(at * SR)
                sfx[i:i + len(s)] += s[: n - i]; at += loop
    blk = SR // 100; nb = n // blk                                            # 덕킹 -12dB (나레이션이 나올 때)
    rms = np.sqrt(np.mean(voice[: nb * blk].reshape(nb, blk) ** 2, axis=1)); on = rms > 0.012
    g = np.ones(nb); cur = 1.0
    for i in range(nb):
        tgt = 10 ** (-12 / 20) if on[i] else 1.0; cur += (tgt - cur) * (0.5 if tgt < cur else 0.04); g[i] = cur
    gain = np.interp(np.arange(n), np.arange(nb) * blk + blk / 2, g)
    out = voice / np.max(np.abs(voice)) * 0.9 + (music + sfx) * gain * 0.5
    out = np.tanh(out * 1.05) / np.tanh(1.05)
    out *= 10 ** (-1.8 / 20) / np.max(np.abs(out))                          # 피크 -1.8 dBFS (AAC로 바꾼 뒤에도 -1.5 아래)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())

def main():
    tmpd = tempfile.mkdtemp(prefix="action03_"); audio = os.path.join(tmpd, "mix.wav"); video = os.path.join(tmpd, "video.mp4")
    mix_audio(audio); nf = int(math.ceil(DUR * FPS))
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", video], stdin=subprocess.PIPE)
    for fi in range(nf): p.stdin.write(render(fi).tobytes())
    p.stdin.close(); p.wait()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-i", audio, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", OUT], check=True)
    print(OUT)

if __name__ == "__main__":
    if "--frames" in sys.argv:
        for s in sys.argv[sys.argv.index("--frames") + 1:]:
            render(round(float(s) * FPS)).save(os.path.join(os.environ.get("OUTDIR", tempfile.gettempdir()), f"cap_{s}.png"))
    else:
        main()
