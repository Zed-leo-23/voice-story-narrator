"""2편 쇼츠 액션 리메이크: 기존 녹음·timeline·장면 그림만 다시 써서 편집·카메라 모션·자막·효과음을 새로 입힌다.

    python3 animation/marvel/action_02.py

입력  recordings/marvel-02-short/엉뚱한동화극장_마블 쇼츠 02 엑스맨 2편.wav, timeline.json,
      animation/marvel/out/scenes/*.gif (xmen2.px.js build), animation/music/hero_loop.wav
출력  recordings/marvel-02-short/엉뚱한동화극장_마블 쇼츠 02 엑스맨 2_액션.mp4  (원본 mp4는 건드리지 않음)
"""
import json, math, os, re, subprocess, sys, tempfile, wave

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from make_short import sentences  # 원본과 같은 문장 나누기

REC = os.path.join(ROOT, "recordings", "marvel-02-short")
VOICE = os.path.join(REC, "엉뚱한동화극장_마블 쇼츠 02 엑스맨 2편.wav")
OUT = os.path.join(REC, "엉뚱한동화극장_마블 쇼츠 02 엑스맨 2_액션.mp4")
SCENES = os.path.join(HERE, "out", "scenes")
FONTS = os.path.join(ROOT, "animation", "fonts")
BGM = os.path.join(ROOT, "animation", "music", "hero_loop.wav")
W, H, FPS, SR = 1080, 1920, 30, 44100
ART = (0, 470, 1080, 1000)            # 그림 영역 x, y, w, h
SUB_Y = 1600                          # 자막 중심
YEL, ORG, INK = "#FFE033", "#FF8A1A", "#1b1630"

tl = json.load(open(os.path.join(REC, "timeline.json"), encoding="utf-8"))
DUR = tl["duration"]

# ---------------------------------------------------------------- 문장·단어 시각 (원본과 같은 글자 비율 방식)
SENTS = []                            # [start, end, text]
LINES = []                            # [start, end, text] 녹음 줄
for sc in tl["scenes"]:
    for l in sc["lines"]:
        LINES.append((l["start"], l["end"], l["text"]))
        ps = sentences(l["text"]); tot = sum(len(p) for p in ps); k = 0
        for p in ps:
            a = l["start"] + (l["end"] - l["start"]) * k / tot; k += len(p)
            SENTS.append((a, l["start"] + (l["end"] - l["start"]) * k / tot, p))


def T(word, nth=0):
    """나레이션이 그 단어에 닿는 시각."""
    hits = []
    for s, e, t in LINES:
        for m in re.finditer(re.escape(word), t):
            hits.append(s + (e - s) * m.start() / max(1, len(t)))
    return hits[nth]


# ---------------------------------------------------------------- 편집 계획
# 컷: (시작, 장면, 초점 x·y(0~1), 종류) — 와이드 → 클로즈업/디테일 → 와이드
CUTS = [
    (0.0, "M01_intro", (0.5, 0.55), "wide"),
    (6.94, "M02_whitehouse", (0.55, 0.6), "wide"),
    (T("나이트크롤러가"), "t02_nightcrawler", (0.5, 0.45), "close"),
    (T("그런데 누군가"), "M04_church", (0.6, 0.6), "wide"),
    (18.76, "M05_stryker", (0.5, 0.6), "wide"),
    (T("울버린의 뼈"), "M05_tank", (0.45, 0.55), "detail"),
    (T("오랜만이구나"), "t02_stryker", (0.5, 0.4), "close"),
    (T("내 작품이"), "M06_attack", (0.55, 0.6), "wide"),
    (34.07, "M09_alliance", (0.5, 0.6), "wide"),
    (T("댐 아래"), "M10_dam", (0.5, 0.5), "detail"),
    (T("댐이 무너지자"), "M14_flood", (0.5, 0.6), "wide"),
    (T("진 그레이가"), "t02_jean", (0.5, 0.45), "close"),
    (T("친구들을 지켜"), "M14_jean", (0.45, 0.6), "wide"),
    (46.03, "M16_cloud", (0.5, 0.45), "wide"),
    (52.69, "M14_phoenix", (0.5, 0.55), "wide"),
]
# 펀치인 (1.0→1.25, 0.25초) · 흔들림 (세기 px, 프레임 수) · 효과음
PUNCH = [T("두 번째"), T("펑!"), T("나이트크롤러가"), T("스트라이커 대령"), T("오랜만이구나"), T("매그니토"),
         T("댐이 무너지자") + 0.2, T("진 그레이가"), T("과학 한 스푼"), T("번쩍"), T("긴 영상")]
C1 = T("셋을"); COUNT = [C1, C1 + 0.45, C1 + 0.9]   # 1·2·3 카운트다운 (번개까지 세기)
SHAKE = [(T("펑!"), 5, 5), (T("나이트크롤러가"), 4, 4), (T("스트라이커 대령"), 4, 4), (T("오랜만이구나"), 5, 5),
         (T("댐이 무너지자") + 0.2, 5, 5), (T("번쩍"), 5, 5)] + [(c, 3 + i, 3 + i) for i, c in enumerate(COUNT)]
FLASH_EXTRA = [(T("펑!"), "#c9a6ff", 3), (T("번쩍"), "#ffffff", 3), (T("댐이 무너지자") + 0.2, "#ffffff", 3)]
RISERS = [T("댐이 무너지자") + 0.2, T("진 그레이가")]   # 이 순간에 끝나는 라이저
KEYWORDS = ["둠스데이", "마블 예습", "두 번째", "엑스맨 투", "하얀 집", "펑!", "순간이동", "나이트크롤러", "조종",
            "스트라이커 대령", "울버린의 뼈", "오랜만이구나", "내 작품", "매그니토", "댐", "무너지자", "진 그레이",
            "지켜 냈지", "과학 한 스푼", "번쩍", "셋", "일 킬로미터", "긴 영상"]


def ease_out(x): return 1 - (1 - x) ** 3
def ease_io(x): return 3 * x * x - 2 * x * x * x
def ease_back(x, s=1.7): x -= 1; return x * x * ((s + 1) * x + s) + 1


# ---------------------------------------------------------------- 그림 불러오기 (gif 프레임, 원래 해상도)
_gif = {}
def gif_frames(name):
    if name not in _gif:
        g = Image.open(os.path.join(SCENES, name + ".gif")); fr, ds = [], []
        for i in range(getattr(g, "n_frames", 1)):
            g.seek(i); fr.append(g.convert("RGB")); ds.append(g.info.get("duration", 167) / 1000)
        _gif[name] = (fr, ds)
    return _gif[name]

def gif_at(name, t):
    fr, ds = gif_frames(name); t %= sum(ds)
    for i, d in enumerate(ds):
        if t < d: return i, fr[i]
        t -= d
    return 0, fr[0]

_bg = {}
def backdrop(name, i, src):
    """그림 영역 뒤를 채우는 어두운 확대본 (같은 그림의 픽셀 그대로)."""
    key = (name, i)
    if key not in _bg:
        s = max(ART[2] / src.width, ART[3] / src.height) * 1.05
        b = src.resize((int(src.width * s), int(src.height * s)), Image.NEAREST)
        b = b.crop(((b.width - ART[2]) // 2, (b.height - ART[3]) // 2, (b.width - ART[2]) // 2 + ART[2], (b.height - ART[3]) // 2 + ART[3]))
        b = b.filter(ImageFilter.GaussianBlur(10))          # 뒤 배경은 흐리고 어둡게: 앞 그림과 겹쳐 보이지 않게
        _bg[key] = Image.blend(b, Image.new("RGB", b.size, "#0b0814"), 0.78)
    return _bg[key]


# ---------------------------------------------------------------- 카메라
def camera(t, cut_i):
    """줌 배율, 팬 (원본 비율 단위). 문장마다 천천히 밀어 넣는 줌 1.0→1.12, 팬 방향은 문장마다 바뀜."""
    c0 = CUTS[cut_i][0]; kind = CUTS[cut_i][3]
    base = {"wide": 1.0, "close": 1.0, "detail": 1.35}[kind]
    # 이 컷 안에서 지금 문장
    si = max([k for k, s in enumerate(SENTS) if s[0] <= max(t, c0) + 1e-6] or [0])
    s0 = max(SENTS[si][0], c0); s1 = SENTS[si][1] if si + 1 >= len(SENTS) else max(SENTS[si + 1][0], s0 + 0.5)
    p = ease_io(min(1, max(0, (t - s0) / max(0.5, s1 - s0))))
    z = base * (1.0 + 0.12 * p)
    d = [(1, 0.3), (-1, -0.2), (0.6, -0.5), (-0.7, 0.4)][si % 4]
    px, py = d[0] * 0.035 * p, d[1] * 0.025 * p
    for pt in PUNCH:                               # 펀치인: 0.25초에 1.25배, 뒤로 0.5초 풀림
        if pt <= t < pt + 0.25: z *= 1 + 0.25 * ease_back((t - pt) / 0.25, 1.2)
        elif pt + 0.25 <= t < pt + 0.75: z *= 1 + 0.25 * (1 - ease_io((t - pt - 0.25) / 0.5))
    return z, px, py

def shake(fi):
    for st, amp, n in SHAKE:
        f0 = round(st * FPS)
        if f0 <= fi < f0 + n:
            r = np.random.default_rng(fi * 7 + int(st * 100))
            k = 1 - (fi - f0) / n
            return int(r.choice([-1, 1]) * amp * (0.5 + 0.5 * k)), int(r.choice([-1, 1]) * amp * 0.7 * (0.5 + 0.5 * k))
    return 0, 0


# ---------------------------------------------------------------- 글씨
def F(size, name="BlackHanSans-Regular.ttf"): return ImageFont.truetype(os.path.join(FONTS, name), size)

def header():
    img = Image.new("RGBA", (W, 440), (0, 0, 0, 0)); d = ImageDraw.Draw(img); y = 70
    for size, parts in [(104, [("어벤져스 둠스데이", "#7CFC4A")]), (92, [("보기 전 ", "#FF3B3B"), ("마블 예습!", "#FFFFFF")]),
                        (96, [("2탄 엑스맨 2 1분 요약", YEL)])]:
        f = F(size); x = (W - sum(f.getlength(p) for p, _ in parts)) / 2
        for p, c in parts:
            d.text((x, y), p, font=f, fill=c, stroke_width=9, stroke_fill="#000000"); x += f.getlength(p)
        y += size + 24
    return img

def colored_runs(text):
    """핵심 단어는 노랑·주황 번갈아, 나머지는 흰색."""
    marks = []
    for kw in KEYWORDS:
        for m in re.finditer(re.escape(kw), text):
            if not any(a < m.end() and m.start() < b for a, b, _ in marks): marks.append((m.start(), m.end(), None))
    marks.sort(); runs, pos = [], 0
    for i, (a, b, _) in enumerate(marks):
        if a > pos: runs.append((text[pos:a], "#FFFFFF"))
        runs.append((text[a:b], YEL if i % 2 == 0 else ORG)); pos = b
    if pos < len(text): runs.append((text[pos:], "#FFFFFF"))
    return runs

_sub = {}
def subtitle(text):
    if text in _sub: return _sub[text]
    f = F(74); runs = colored_runs(text)
    # 줄바꿈: 낱말 단위로 1000px 안에
    words = []
    for t, c in runs:
        for i, wd in enumerate(re.split(r"(\s+)", t)):
            if wd: words.append((wd, c))
    lines, cur, cw = [], [], 0
    for wd, c in words:
        w = f.getlength(wd)
        if cw + w > 980 and cur and not wd.isspace():
            lines.append(cur); cur, cw = [], 0
        if wd.isspace() and not cur: continue
        cur.append((wd, c)); cw += w
    if cur: lines.append(cur)
    lh = 96; img = Image.new("RGBA", (W, lh * len(lines) + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    for li, ln in enumerate(lines):
        x = (W - sum(f.getlength(wd) for wd, _ in ln)) / 2
        for wd, c in ln:
            d.text((x, 20 + li * lh), wd, font=f, fill=c, stroke_width=8, stroke_fill="#000000"); x += f.getlength(wd)
    _sub[text] = img
    return img

COUNT_IMG = {}
def count_img(n):
    if n not in COUNT_IMG:
        f = F(320); img = Image.new("RGBA", (420, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
        d.text((210, 210), str(n), font=f, fill=YEL if n < 3 else ORG, stroke_width=16, stroke_fill=INK, anchor="mm")
        COUNT_IMG[n] = img
    return COUNT_IMG[n]

def paste_scaled(canvas, img, cx, cy, s, alpha=1.0):
    if s != 1: img = img.resize((max(1, int(img.width * s)), max(1, int(img.height * s))), Image.BILINEAR)
    if alpha < 1:
        a = img.getchannel("A").point(lambda v: int(v * alpha)); img = img.copy(); img.putalpha(a)
    canvas.alpha_composite(img, (int(cx - img.width / 2), int(cy - img.height / 2)))


# ---------------------------------------------------------------- 한 프레임
HEAD = header()
FOOT = Image.new("RGBA", (W, 80), (0, 0, 0, 0))
ImageDraw.Draw(FOOT).text((W / 2, 40), "엉뚱한 동화극장 · 전체 이야기는 긴 영상에서", font=F(40, "NanumGothic-ExtraBold.ttf"),
                          fill="#bbbbbb", stroke_width=4, stroke_fill="#000000", anchor="mm")
CUT_T = [c[0] for c in CUTS]

def render(fi):
    t = fi / FPS
    ci = max(k for k, c in enumerate(CUTS) if c[0] <= t + 1e-6)
    name, focus = CUTS[ci][1], CUTS[ci][2]
    gi, src = gif_at(name, t - CUTS[ci][0])
    frame = Image.new("RGBA", (W, H), "#000000")
    # 그림 영역: 어두운 배경 + 카메라가 움직이는 그림
    sx, sy = shake(fi)
    frame.paste(backdrop(name, gi, src), (ART[0] + sx // 2, ART[1] + sy // 2))
    fit = min(ART[2] / src.width, ART[3] / src.height)
    fw, fh = int(src.width * fit), int(src.height * fit)
    z, px, py = camera(t, ci)
    cw, ch = src.width / z, src.height / z
    cx = min(max(focus[0] * src.width + px * src.width, cw / 2), src.width - cw / 2)
    cy = min(max(focus[1] * src.height + py * src.height, ch / 2), src.height - ch / 2)
    if z <= 1.0001: cx, cy = src.width / 2, src.height / 2
    crop = src.crop((int(round(cx - cw / 2)), int(round(cy - ch / 2)), int(round(cx + cw / 2)), int(round(cy + ch / 2))))
    fg = crop.resize((fw, fh), Image.NEAREST)
    frame.paste(fg, (ART[0] + (ART[2] - fw) // 2 + sx, ART[1] + (ART[3] - fh) // 2 + sy))
    # 카운트다운 1·2·3
    for n, ct in enumerate(COUNT, 1):
        nxt = COUNT[n] if n < 3 else ct + 0.9
        if ct <= t < nxt:
            k = (t - ct) / 0.15
            s = 1.6 - 0.6 * ease_out(min(1, k)); a = 1.0 if n < 3 or t < ct + 0.6 else max(0, 1 - (t - ct - 0.6) / 0.3)
            paste_scaled(frame, count_img(n), W / 2 + sx, ART[1] + ART[3] / 2 + sy, s, a)
    # 컷 전환 플래시 (2~3프레임, 흰색·노랑 번갈아) + 액션 비트 플래시
    flashes = [(c, "#ffffff" if k % 2 else "#fff3a0", 3) for k, c in enumerate(CUT_T[1:])] + FLASH_EXTRA
    for st, col, n in flashes:
        f0 = round(st * FPS)
        if f0 <= fi < f0 + n:
            a = int(230 * (1 - (fi - f0) / n))
            frame.alpha_composite(Image.new("RGBA", (ART[2], ART[3]), Image.new("RGB", (1, 1), col).getpixel((0, 0)) + (a,)), (ART[0], ART[1]))
    # 상단 배너: 시작할 때 한 번 슬라이드 인
    hy = -440 + 440 * ease_back(min(1, t / 0.45), 1.3)
    frame.alpha_composite(HEAD, (0, int(hy))) if hy > -440 else None
    # 자막 팝
    for a, b, text in SENTS:
        if a <= t < (b if b - a > 0.3 else a + 0.3):
            k = (t - a) / 0.15
            s = 1.0 + 0.12 * math.sin(math.pi * min(1, k)) if k < 1 else 1.0
            img = subtitle(text)
            paste_scaled(frame, img, W / 2, SUB_Y, s, min(1, 0.4 + k))
            break
    frame.alpha_composite(FOOT, (0, H - 160))
    return frame.convert("RGB")


# ---------------------------------------------------------------- 소리: 효과음 합성 + BGM 에너지 업 + 덕킹
def load_wav(path, sr=SR, extra=()):
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *extra, "-i", path, "-ac", "1", "-ar", str(sr), "-t", f"{DUR:.3f}", tmp], check=True)
    with wave.open(tmp) as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    os.remove(tmp); return a

def lowpass(x, cut):
    """한 극 저역 필터, cut 은 0~1 계수 배열 또는 수."""
    y = np.empty_like(x); acc = 0.0; c = np.broadcast_to(cut, x.shape)
    for i in range(len(x)): acc += c[i] * (x[i] - acc); y[i] = acc
    return y

rng = np.random.default_rng(2)
def t_(d): return np.arange(int(SR * d)) / SR
def whoosh(d=0.32):
    t = t_(d); env = np.sin(np.pi * t / d) ** 2
    return lowpass(rng.standard_normal(len(t)), 0.02 + 0.25 * env) * env * 1.6
def impact(d=0.45, f0=110, f1=42, amp=1.0):
    t = t_(d); f = f1 + (f0 - f1) * np.exp(-t * 18)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7)
    hit = lowpass(rng.standard_normal(len(t)), 0.3) * np.exp(-t * 40)
    return (body * 0.9 + hit * 0.6) * amp
def bamf():
    t = t_(0.35); return impact(0.35, 300, 90, 0.8) + lowpass(rng.standard_normal(len(t)), 0.15) * np.exp(-t * 14) * 0.8
def riser(d=1.5):
    t = t_(d); p = t / d
    tone = np.sin(2 * np.pi * np.cumsum(180 + 1100 * p ** 2) / SR) * 0.25
    return (lowpass(rng.standard_normal(len(t)), 0.01 + 0.3 * p) * 1.2 + tone) * p ** 2
def thunder():
    t = t_(1.4); boom = np.zeros(len(t)); b = impact(0.6, 90, 35, 1.0); boom[: len(b)] += b
    return boom + lowpass(rng.standard_normal(len(t)), 0.02) * np.exp(-t * 2.2) * 3
def blip(fr):
    t = t_(0.18); return np.sin(2 * np.pi * fr * t) * np.exp(-t * 18) * 0.35

def mix_audio(path):
    voice = load_wav(VOICE)
    n = len(voice)
    # BGM: 기존 곡을 12% 빠르고 높게 + 같은 빠르기의 킥·하이햇
    fast = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-stream_loop", "-1", "-i", BGM, "-af", "asetrate=32000*1.12,aresample=44100",
                    "-ac", "1", "-t", f"{DUR:.3f}", fast], check=True)
    with wave.open(fast) as w: bgm = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    os.remove(fast); bgm = np.pad(bgm, (0, max(0, n - len(bgm))))[:n]
    beat = 60 / (100 * 1.12); drums = np.zeros(n)
    kick = impact(0.25, 140, 50, 0.9); hat = lowpass(rng.standard_normal(int(SR * 0.05)), 0.9) * np.exp(-t_(0.05) * 90) * 0.25
    hat = hat - lowpass(hat, 0.3)
    k = 0
    while k * beat < DUR:
        i = int(k * beat * SR); j = int((k + 0.5) * beat * SR)
        drums[i:i + len(kick)] += kick[: n - i]; drums[j:j + len(hat)] += hat[: max(0, n - j)]
        k += 1
    music = bgm * 0.30 + drums * 0.28
    # 효과음
    sfx = np.zeros(n)
    def add(snd, at, g=1.0):
        i = int(at * SR)
        if 0 <= i < n: sfx[i:i + len(snd)] += snd[: n - i] * g
    for c in CUT_T[1:]: add(whoosh(), c - 0.18, 0.9)
    for st, amp, _ in SHAKE: add(impact(), st, 0.5 + 0.12 * amp)
    add(bamf(), T("펑!"), 1.1)
    add(thunder(), T("번쩍"), 0.9)
    for r in RISERS: add(riser(1.5), r - 1.5, 0.8)
    for i, c in enumerate(COUNT): add(blip([880, 990, 1320][i]), c, 1.0)
    add(impact(0.9, 90, 30, 1.3), T("댐이 무너지자") + 0.2, 1.0)
    # 덕킹: 나레이션이 나오는 동안 BGM·효과음 -12dB
    blk = SR // 100; nb = n // blk
    rms = np.sqrt(np.mean(voice[: nb * blk].reshape(nb, blk) ** 2, axis=1))
    on = rms > 0.012
    g = np.ones(nb); cur = 1.0
    for i in range(nb):
        tgt = 10 ** (-12 / 20) if on[i] else 1.0
        cur += (tgt - cur) * (0.5 if tgt < cur else 0.04)      # 빠르게 내리고 천천히 올림
        g[i] = cur
    gain = np.interp(np.arange(n), np.arange(nb) * blk + blk / 2, g)
    bus = (music + sfx) * gain
    vpk = np.max(np.abs(voice))
    out = voice / vpk * 0.9 + bus * 0.9 * 0.55
    out = np.tanh(out * 1.05) / np.tanh(1.05)              # 부드러운 리미터
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())


def main():
    tmpd = tempfile.mkdtemp(prefix="action02_")
    audio = os.path.join(tmpd, "mix.wav"); video = os.path.join(tmpd, "video.mp4")
    mix_audio(audio); print("audio ok", flush=True)
    nf = int(math.ceil(DUR * FPS))
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", video], stdin=subprocess.PIPE)
    for fi in range(nf):
        p.stdin.write(render(fi).tobytes())
        if fi % 300 == 0: print("frame", fi, "/", nf, flush=True)
    p.stdin.close(); p.wait()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-i", audio, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", OUT], check=True)
    print(OUT)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--frames":            # 확인용 프레임만
        for s in sys.argv[2:]:
            render(round(float(s) * FPS)).save(os.path.join(os.environ.get("OUTDIR", tempfile.gettempdir()), f"act_{s}.png"))
    else:
        main()
