"""마블 예습 7편 로키 — 30초 완결판 쇼츠 v2 (1080x1920, 32.6초, 새 녹음 없음). 기존 highlight_07.py(56.47초)는 그대로 둔다.
본편 녹음·85컷 타임라인 안에서 기승전결 대사 10개만 골라, 실제 무음 경계에서 잘라 0.1초 간격으로 이어 붙인다.
훅: 첫 3초 '또 다른 로키라네', 5~10초 실비 등장(사건 전환) → 머무는 자·멀티버스 → 시간의 실 → 혼자 버티는 자리 → 진짜 히어로.
롱폼 유도 문구·엔딩 카드 없음. 끝은 0.6초 여운(소리만 천천히 사라짐). 로고·제목·자막은 y 290~1500 (3:4 크롭 y240~1680 안).
    python3 animation/marvel/highlight_07_v2.py [--frames 1 7 20] [--crop34 ...] [--procs 4]
    python3 animation/marvel/highlight_07_v2.py --en   → marvel07_short_v2_en_sub.mp4 ('마블 예습' 태그 없음, 영문 훅 + 영어 자막 병기)
"""
import os, sys, math, json, time, wave, tempfile, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw
from multiprocessing import Pool
import highlight_07 as H
from highlight_07 import E, EP, W, ART_Y, ART_H, LOGO_Y, TITLE_Y, SAFE_TOP, SAFE_BOTTOM, CROP34, F
from cutengine import A

FPS, SR = 30, 44100
GAP, TAIL = 0.10, 0.60
EN = "--en" in sys.argv          # 영어 병기판: 태그를 빼고 영문 훅 1줄 + 대사마다 영어 자막
OUT = os.path.join(E.ROOT, "recordings", "marvel-07", "marvel07_short_v2_en_sub.mp4" if EN else "marvel07_short_v2.mp4")
# (원본 시작, 원본 끝, 자막) — 원본 시각은 marvel07_voice_soft.wav 기준, 앞뒤 무음 경계
SEGS = [
    (167.70, 172.30, "그런데 그 변종이, 바로 또 다른 로키라네."),                 # 기: 반전 훅 (모비우스)
    (174.90, 175.78, "또 다른 나라고?"),
    (218.26, 219.28, "이름은 실비."),                                           # 5~10초: 사건 전환
    (219.74, 222.98, "실비도 다른 시간 줄기에서 태어난 로키였던 거야."),
    (364.24, 366.58, "실비는 머무는 자를 물리쳐 버렸지."),                       # 승: 시간 관리국의 주인
    (367.38, 371.80, "그러자 시간의 강에서 수많은 가지가 쑥쑥 뻗어 나오기 시작했어."),
    (455.10, 459.42, "누군가 직접, 그 모든 시간의 실을 붙잡고 있어야 한다는 걸."),  # 전: 로키의 선택
    (466.98, 470.28, "흩어져 끊어지려던 초록빛 시간의 실들을 하나하나 붙잡았어."),
    (506.18, 510.70, "친구들과 모든 우주를 지키기 위해 혼자 영원히 버티는 자리였어."),  # 결: 여운
    (511.64, 514.10, "로키는 드디어 진짜 히어로가 된 거야."),
]
EN_HOOK = "Loki meets another Loki? Saving the universe"
EN_SUBS = [
    "But that variant... is another Loki.",
    "Another me?",
    "Her name is Sylvie.",
    "Sylvie was a Loki born on another timeline.",
    "Sylvie defeated the One Who Remains.",
    "Then countless branches burst from the river of time.",
    "Someone had to hold every thread of time.",
    "He caught the green threads that were about to break.",
    "Alone, forever, to protect his friends and every universe.",
    "Loki finally became a real hero.",
]
EN_FONT, EN_HOOK_SIZE, EN_SUB_SIZE, EN_COL = "NanumGothic-ExtraBold.ttf", 36, 40, "#ECECEC"   # 한국어 자막 68px 의 약 59%

def en_line_block(text, size, maxw=W - 120, stroke=3):
    """작은 영어 글줄: 연회색 + 검은 테두리. 폭을 넘으면 낱말 경계에서 2줄로 나눈다."""
    f = F(size, EN_FONT); lines = [text]
    if f.getlength(text) > maxw:
        ws = text.split(); best = None
        for k in range(1, len(ws)):
            a, b = " ".join(ws[:k]), " ".join(ws[k:]); m = max(f.getlength(a), f.getlength(b))
            if best is None or m < best[0]: best = (m, [a, b])
        lines = best[1]
    lh = size + 8; im = Image.new("RGBA", (W, lh * len(lines) + 2 * stroke + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k, ln in enumerate(lines): d.text((W / 2, stroke + 2 + k * lh), ln, font=f, fill=EN_COL, anchor="mt", stroke_width=stroke, stroke_fill="#000000")
    return im.crop(im.getbbox())

TITLE = [[("악당 로키가 ", "#FFFFFF"), ("또 다른 로키", "#7CFC4A"), ("를 만났다?!", "#FFFFFF")],
         [("우주를 지킨 ", "#FFE033"), ("로키의 마지막 선택", "#FFFFFF")]]
EP.keywords = ["또 다른 로키라네", "또 다른 나라고", "실비", "머무는 자를", "수많은 가지가", "시간의 실을", "시간의 실들을", "모든 우주를", "혼자 영원히", "진짜 히어로가"]   # 낱말 단위로 (줄바꿈이 낱말 가운데서 나지 않게)

# 출력 시간표: 각 대사의 출력 시작 = 앞 대사 끝 + GAP
OUTS = []; t = 0.0
for a, b, txt in SEGS: OUTS.append((t, t + (b - a), a, b, txt)); t += (b - a) + GAP
DUR = round(OUTS[-1][1] + TAIL, 3)

def src_time(t):
    """출력 시각 → 본편 시각 (대사 사이 0.1초는 다음 대사 첫 그림, 끝 여운은 마지막 그림)."""
    for i, (o0, o1, a, b, _) in enumerate(OUTS):
        if t < o1: return a + max(0.0, t - o0), i
        if i + 1 < len(OUTS) and t < OUTS[i + 1][0]: return OUTS[i + 1][2], i + 1
    return OUTS[-1][3] - 0.02, len(OUTS) - 1

def fit_block(lines, sizes=(84, 70), maxw=W - 60, gap=12):
    out = []
    for parts, sz in zip(lines, sizes):
        f = F(sz); tw = sum(f.getlength(p) for p, _ in parts)
        if tw > maxw: sz = int(sz * maxw / tw)
        out.append((sz, parts))
    return H.text_block(out, gap=gap)

OV = {}
TAG = [("어벤져스: 둠스데이 보기 전 ", "#FFFFFF"), ("마블 예습!", "#7CFC4A")]
TAG_SIZE = 42
def tag_pill():
    """로고 아래 얇은 태그 줄: 반투명 검정 알약 + 노란 테두리 + '마블 예습!' 초록 강조."""
    f = F(TAG_SIZE); tw = sum(f.getlength(p) for p, _ in TAG); w, h = int(tw + 56), TAG_SIZE + 22
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=h // 2, fill=(0, 0, 0, 190), outline="#FFE033", width=4); x = 28
    for p, c in TAG: d.text((x, h / 2 + 1), p, font=f, fill=c, anchor="lm", stroke_width=3, stroke_fill="#000000"); x += f.getlength(p)
    return im

def ov():
    if OV: return OV
    OV["logo"] = H.logo(); OV["subs"] = [EP.short_sub(s[2]) for s in SEGS]
    if EN:      # 태그 없음 → 훅은 원래 크기(84/70), 그 아래 작은 영문 훅 1줄
        OV["title"] = fit_block(TITLE); OV["title_y"] = TITLE_Y; OV["title_min"] = LOGO_Y + OV["logo"].height + 4
        OV["en_hook"] = en_line_block(EN_HOOK, EN_HOOK_SIZE); OV["en_subs"] = [en_line_block(x, EN_SUB_SIZE) for x in EN_SUBS]
    else:
        OV["tag"] = tag_pill(); OV["title"] = fit_block(TITLE, sizes=(80, 66), gap=10)
        OV["tag_y"] = LOGO_Y + OV["logo"].height + 8; OV["title_y"] = OV["tag_y"] + OV["tag"].height + 8; OV["title_min"] = OV["tag_y"] + OV["tag"].height + 4
    return OV

def karaoke(im, u):
    """읽는 속도에 맞춰 글자가 왼쪽 윗줄부터 차례로 밝아진다 (아직 안 읽은 부분은 조금 어둡게)."""
    u = min(1.0, max(0.0, u * 1.08)); al = np.asarray(im).copy(); h, w = al.shape[:2]
    rows = np.where(al[..., 3].max(axis=1) > 0)[0]
    if not len(rows): return im
    lines = []; st = rows[0]
    for r0, r1 in zip(rows[:-1], rows[1:]):
        if r1 - r0 > 6: lines.append((st, r0 + 1)); st = r1
    lines.append((st, rows[-1] + 1))
    spans = [(y0, y1, *np.where(al[y0:y1, :, 3].max(axis=0) > 0)[0][[0, -1]]) for y0, y1 in lines]
    total = sum(x1 - x0 for _, _, x0, x1 in spans); done = u * total
    for y0, y1, x0, x1 in spans:
        cut = x0 + max(0, min(x1 - x0, done)); done -= (x1 - x0)
        al[y0:y1, int(cut):, :3] = (al[y0:y1, int(cut):, :3] * 0.55).astype(np.uint8)
    return Image.fromarray(al)

def frame(t):
    o = ov(); T, i = src_time(t)
    fr = Image.new("RGBA", (W, 1920), "#000000")
    art = EP.art(T, W, ART_H); a = np.asarray(art)
    top = a[0:2].reshape(-1, 3).mean(0); bot = a[-2:].reshape(-1, 3).mean(0)
    oy = 46; band = np.zeros((ART_H + 2 * oy + 40, W, 3), np.float32)
    band[:oy] = top * (np.arange(oy) / oy)[:, None, None]
    nb = band.shape[0] - oy - ART_H; band[oy + ART_H:] = bot * (1 - np.arange(nb) / nb)[:, None, None]
    b = Image.fromarray(band.astype(np.uint8)); b.paste(art, (0, oy)); fr.paste(b, (0, ART_Y - oy))
    im = karaoke(o["subs"][i], (t - OUTS[i][0]) / max(0.1, OUTS[i][1] - OUTS[i][0]))
    kk = (t - OUTS[i][0]) / 0.15                                        # 대사가 바뀌면 자막이 톡 튀어나오며 이어진다
    if 0 <= kk < 1: sc = 1 + 0.12 * math.sin(math.pi * kk); im = im.resize((round(im.width * sc), round(im.height * sc)), Image.BILINEAR)
    cy = H.sub_cy(im.height); sy = round(cy - im.height / 2); fr.alpha_composite(im, (round(W / 2 - im.width / 2), sy))
    if EN:      # 영어 자막: 한국어 자막 자리는 그대로, 그 글자 바로 아래 (그림을 가리지 않게 아래로 붙인다)
        en = o["en_subs"][i]; fr.alpha_composite(en, ((W - en.width) // 2, sy + im.getbbox()[3] + 14))
    # 위에서부터: 로고 → '마블 예습' 태그 줄 → 2줄 훅 (모두 그림 위쪽, 그림을 가리지 않음)
    fr.alpha_composite(o["logo"], ((W - o["logo"].width) // 2, LOGO_Y))
    if not EN: fr.alpha_composite(o["tag"], ((W - o["tag"].width) // 2, o["tag_y"]))
    hy = round(max(o["title_y"] - (1 - min(1, t / 0.4)) ** 3 * 60, o["title_min"]))
    fr.alpha_composite(o["title"], (0, hy))
    if EN:      # 영문 훅: 한국어 훅 글자 바로 아래 (같이 내려온다)
        fr.alpha_composite(o["en_hook"], ((W - o["en_hook"].width) // 2, hy + o["title"].getbbox()[3] + 8))
    return fr.convert("RGB")

def audio(path):
    """대사 10개를 0.1초 간격으로 잇고(이음새 10ms 페이드), BGM 은 계속 흐르며 대사 아래로 -12dB, 대사가 바뀔 때 작은 '뽀옹'."""
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", EP.voice, "-ac", "1", "-ar", str(SR), tmp], check=True)
    with wave.open(tmp) as w: v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    os.remove(tmp); n = int(DUR * SR); voice = np.zeros(n); fd = int(0.01 * SR)
    for o0, o1, a, b, _ in OUTS:
        seg = v[int(a * SR): int(b * SR)].copy(); seg[:fd] *= np.linspace(0, 1, fd); seg[-fd:] *= np.linspace(1, 0, fd)
        i = int(o0 * SR); voice[i:i + len(seg)] = seg[: n - i]
    voice = voice / np.max(np.abs(v)) * 0.9
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-stream_loop", "-1", "-i", A.BGM, "-ac", "1", "-ar", str(SR), "-t", f"{DUR:.3f}", tmp], check=True)
    with wave.open(tmp) as w: bgm = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    os.remove(tmp); bgm = np.pad(bgm, (0, max(0, n - len(bgm))))[:n]
    sfx = np.zeros(n)
    for o0, *_ in OUTS[1:]:
        s = A.SFX["pop"][0]() * A.SFX["pop"][1] * 0.5; i = int(o0 * SR); sfx[i:i + len(s)] += s[: n - i]
    blk = SR // 100; nbk = n // blk; on = np.sqrt(np.mean(voice[: nbk * blk].reshape(nbk, blk) ** 2, axis=1)) > 0.012
    gg = np.ones(nbk); cur = 1.0
    for k in range(nbk): tgt = 10 ** (-12 / 20) if on[k] else 1.0; cur += (tgt - cur) * (0.5 if tgt < cur else 0.04); gg[k] = cur
    gain = np.interp(np.arange(n), np.arange(nbk) * blk + blk / 2, gg)
    out = voice + (bgm * 0.22 + sfx) * gain * 0.5
    fi = int(0.05 * SR); out[:fi] *= np.linspace(0, 1, fi); fo = int(TAIL * SR); out[-fo:] *= np.linspace(1, 0, fo) ** 1.5    # 끝 여운
    out = np.tanh(out * 1.05) / np.tanh(1.05); out *= 10 ** (-2.0 / 20) / np.max(np.abs(out))
    with wave.open(path, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())

def render_chunk(args):
    f0, f1, path = args
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x1920", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", "-g", "60", path], stdin=subprocess.PIPE)
    for fi in range(f0, f1): p.stdin.write(frame(fi / FPS).tobytes())
    p.stdin.close(); p.wait(); return path

def render(procs=4):
    t0 = time.time(); n = round(DUR * FPS); tmp = tempfile.mkdtemp(); step = math.ceil(n / procs); ov()
    jobs = [(k * step, min(n, (k + 1) * step), os.path.join(tmp, f"c{k}.mp4")) for k in range(procs)]
    with Pool(procs) as pool: pool.map(render_chunk, jobs)
    lst = os.path.join(tmp, "l.txt"); open(lst, "w").write("".join(f"file '{j[2]}'\n" for j in jobs))
    vid = os.path.join(tmp, "v.mp4"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vid], check=True)
    aud = os.path.join(tmp, "a.wav"); audio(aud)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vid, "-i", aud, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                    "-movflags", "+faststart", "-t", f"{DUR:.3f}", OUT], check=True)
    return OUT, n, round(time.time() - t0, 1)

if __name__ == "__main__":
    a = sys.argv; od = os.environ.get("OUTDIR", ".")
    if "--plan" in a:
        for o0, o1, s0, s1, txt in OUTS: print(f"{o0:6.2f}~{o1:6.2f}  src {s0:.2f}~{s1:.2f}  {txt}")
        print("DUR", DUR); sys.exit()
    if "--frames" in a:
        os.makedirs(od, exist_ok=True)
        for t in a[a.index("--frames") + 1:]: frame(float(t)).save(os.path.join(od, f"v2_{t}.png"))
        sys.exit()
    procs = int(a[a.index("--procs") + 1]) if "--procs" in a else 4
    print(json.dumps(render(procs), ensure_ascii=False))
