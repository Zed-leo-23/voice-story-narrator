"""마블 예습 8편 샹치 — 30초 완결판 쇼츠 v2 + 영어 자막 병기 (1080x1920, 새 녹음 없음). 기존 highlight_08.py(52.7초)는 그대로 둔다.
7편 marvel07_short_v2_en_sub.mp4 와 같은 형식: 태그 없음 · 2줄 한국어 훅 + 작은 영문 훅 1줄 · 대사마다 한국어 자막 + 그 아래 작은 영어 자막.
본편 녹음·88컷 안에서 기승전결 대사 10개만 골라, 실제 무음 경계(-42dB)에서 잘라 0.1초 간격으로 이어 붙인다.
  0~3초  : '엄마는 정말 그 문 뒤에 있는 걸까?' (질문 훅)
  5~10초 : '그 괴물이 엄마 목소리를 흉내 내서, 아빠를 꾀어내고 있었던 거지.' (사건 전환)
  → 샹치의 외침 → 아빠와 아들의 싸움 → 웬우가 속았음을 깨달음 → 아들을 지키고 텐 링즈를 넘겨줌 → '아들을 사랑하는 아빠' (여운)
롱폼 유도 문구·엔딩 카드 없음. 끝은 1.2초 여운(마지막 그림 + 소리만 천천히 사라짐).
로고는 오른쪽 위 고정. 로고·훅·자막 모두 y 290~1680 안 (3:4 크롭 y240~1680, 제목은 y290 아래).
    python3 animation/marvel/highlight_08_v2.py [--plan] [--frames 1 7 20] [--sheet34] [--procs 4]
"""
import os, sys, math, json, time, wave, tempfile, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw
from multiprocessing import Pool
import highlight_08 as H
from highlight_08 import E, EP, W, ART_Y, ART_H, LOGO_Y, TITLE_Y, SAFE_TOP, SAFE_BOTTOM, CROP34, F
from cutengine import A

FPS, SR = 30, 44100
GAP, TAIL = 0.10, 1.20
OUT = os.path.join(E.ROOT, "recordings", "marvel-08", "marvel08_short_v2_en_sub.mp4")
SHEET34 = os.path.join(E.ROOT, "recordings", "marvel-08", "marvel08_short_v2_en_sub_crop_3x4.png")
# (원본 시작, 원본 끝, 한국어 자막, 영어 자막) — full_story.wav 기준, 앞뒤 무음(-42dB) 경계
SEGS = [
    (311.38, 313.72, "엄마는 정말 그 문 뒤에 있는 걸까?", "Is Mom really behind that door?"),                     # 기: 질문 훅
    (377.91, 380.46, "그 문 뒤에 있는 건 엄마가 아니었어.", "It wasn't Mom behind the door."),
    (389.92, 394.69, "그 괴물이 엄마 목소리를 흉내 내서, 아빠를 꾀어내고 있었던 거지.", "A monster copied Mom's voice to lure Dad in."),  # 5~10초: 사건 전환
    (432.11, 436.28, "아빠, 그 목소리는 엄마가 아니에요!", "Dad, that voice isn't Mom!"),                        # 승: 샹치의 외침
    (443.50, 445.65, "아빠와 아들의 싸움이 시작됐어.", "The fight between father and son began."),
    (482.79, 484.57, "그때서야 웬우는 깨달았어.", "Only then did Wenwu realize..."),                              # 전: 깨달음
    (485.12, 486.43, "자기가 속았다는 걸.", "...that he had been tricked."),
    (487.84, 492.13, "웬우는 마지막 순간, 아들을 지키려고 괴물 앞을 막아섰어.", "At the last moment, Wenwu stood before the monster to protect his son."),
    (492.83, 496.06, "그리고 텐 링즈를 샹치에게 넘겨주고 떠났어.", "Then he gave the Ten Rings to Shang-Chi and was gone."),
    (498.67, 501.60, "마지막에는 아들을 사랑하는 아빠였던 거야.", "In the end, he was a dad who loved his son."),   # 결: 여운
]
TITLE = [[("엄마 목소리", "#FF8AD8"), ("에 속은 아빠?!", "#FFFFFF")],
         [("아빠가 마지막에 ", "#FFE033"), ("남긴 것", "#7CFC4A")]]
EN_HOOK = "Dad fooled by Mom's voice? His last gift to his son"
EN_FONT, EN_HOOK_SIZE, EN_SUB_SIZE, EN_COL = "NanumGothic-ExtraBold.ttf", 36, 40, "#ECECEC"   # 한국어 자막 68px 의 약 59%
LOGO_SCALE, LOGO_MARGIN = 0.78, 36
EP.keywords = ["엄마는", "문 뒤에", "엄마가", "괴물이", "엄마 목소리를", "아빠와 아들의", "깨달았어", "속았다는", "아들을", "텐 링즈를", "사랑하는"]

OUTS = []; t = 0.0
for a, b, ko, en in SEGS: OUTS.append((t, t + (b - a), a, b, ko, en)); t += (b - a) + GAP
DUR = round(OUTS[-1][1] + TAIL, 3)

def src_time(t):
    """출력 시각 → 본편 시각 (대사 사이 0.1초는 다음 대사 첫 그림, 끝 여운은 마지막 그림)."""
    for i, (o0, o1, a, b, *_) in enumerate(OUTS):
        if t < o1: return a + max(0.0, t - o0), i
        if i + 1 < len(OUTS) and t < OUTS[i + 1][0]: return OUTS[i + 1][2], i + 1
    return OUTS[-1][3] - 0.02, len(OUTS) - 1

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

def fit_block(lines, sizes=(84, 70), maxw=W - 60, gap=12):
    out = []
    for parts, sz in zip(lines, sizes):
        f = F(sz); tw = sum(f.getlength(p) for p, _ in parts)
        if tw > maxw: sz = int(sz * maxw / tw)
        out.append((sz, parts))
    return H.text_block(out, gap=gap)

OV = {}
def ov():
    if OV: return OV
    lg = H.logo(); OV["logo"] = lg.resize((round(lg.width * LOGO_SCALE), round(lg.height * LOGO_SCALE)), Image.LANCZOS)
    OV["logo_xy"] = (W - OV["logo"].width - LOGO_MARGIN, LOGO_Y)
    OV["subs"] = [EP.short_sub(s[2]) for s in SEGS]; OV["en_subs"] = [en_line_block(s[3], EN_SUB_SIZE) for s in SEGS]
    OV["title"] = fit_block(TITLE); OV["title_y"] = LOGO_Y + OV["logo"].height + 14; OV["title_min"] = OV["title_y"]
    OV["en_hook"] = en_line_block(EN_HOOK, EN_HOOK_SIZE)
    return OV

def karaoke(im, u):
    """읽는 속도에 맞춰 글자가 왼쪽 윗줄부터 차례로 밝아진다 (아직 안 읽은 부분은 조금 어둡게)."""
    u = min(1.0, max(0.0, u * 1.08)); al = np.asarray(im).copy()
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

BOXES = {}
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
    en = o["en_subs"][i]; ey = sy + im.getbbox()[3] + 14                # 영어 자막: 한국어 자막 바로 아래
    fr.alpha_composite(en, ((W - en.width) // 2, ey))
    fr.alpha_composite(o["logo"], o["logo_xy"])                         # 로고: 오른쪽 위 고정
    hy = round(max(o["title_y"] - (1 - min(1, t / 0.4)) ** 3 * 60, o["title_min"]))
    fr.alpha_composite(o["title"], (0, hy))
    eh = hy + o["title"].getbbox()[3] + 8
    fr.alpha_composite(o["en_hook"], ((W - o["en_hook"].width) // 2, eh))
    BOXES.update(logo=(LOGO_Y, LOGO_Y + o["logo"].height), title=(hy + o["title"].getbbox()[1], hy + o["title"].getbbox()[3]),
                 en_hook=(eh, eh + o["en_hook"].height), art=(ART_Y, ART_Y + ART_H), ko_sub=(sy, sy + im.height), en_sub=(ey, ey + en.height))
    return fr.convert("RGB")

def audio(path):
    """대사 10개를 0.1초 간격으로 잇고(이음새 10ms 페이드), BGM 은 계속 흐르며 대사 아래로 -12dB, 대사가 바뀔 때 작은 '뽀옹'."""
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", EP.voice, "-ac", "1", "-ar", str(SR), tmp], check=True)
    with wave.open(tmp) as w: v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    os.remove(tmp); n = int(DUR * SR); voice = np.zeros(n); fd = int(0.01 * SR)
    for o0, o1, a, b, *_ in OUTS:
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

def safe_check():
    """모든 대사 시점에서 요소 위·아래 y 를 모아, 3:4 크롭(y240~1680)·제목 y290 아래를 확인."""
    worst = {}
    for o0, o1, *_ in OUTS:
        for t in (o0 + 0.05, o0 + 0.1, (o0 + o1) / 2):
            frame(t)
            for k, (y0, y1) in BOXES.items(): w = worst.get(k, (9e9, -9e9)); worst[k] = (min(w[0], y0), max(w[1], y1))
    ok = all(CROP34[0] <= y0 and y1 <= CROP34[1] for y0, y1 in worst.values()) and worst["title"][0] >= SAFE_TOP and worst["logo"][0] >= SAFE_TOP
    return worst, ok

if __name__ == "__main__":
    a = sys.argv; od = os.environ.get("OUTDIR", ".")
    if "--plan" in a:
        for o0, o1, s0, s1, ko, en in OUTS: print(f"{o0:6.2f}~{o1:6.2f}  src {s0:.2f}~{s1:.2f}  {ko} | {en}")
        print("DUR", DUR, "gap", GAP); sys.exit()
    if "--safe" in a: print(safe_check()); sys.exit()
    if "--frames" in a:
        os.makedirs(od, exist_ok=True)
        for t in a[a.index("--frames") + 1:]: frame(float(t)).save(os.path.join(od, f"v2_{t}.png"))
        sys.exit()
    if "--sheet34" in a:      # 3:4 크롭 검증 시트: 시점마다 전체(왼쪽) + 크롭(오른쪽), 크롭 선(청록)·세이프존(빨강)
        ts = [0.5, 2.0, 7.0, 12.5, 18.0, 23.5, 27.0, DUR - 0.6]; cells = []
        for t in ts:
            f = frame(t); full = f.copy(); dd = ImageDraw.Draw(full)
            for y, col in ((CROP34[0], "#00FFFF"), (CROP34[1], "#00FFFF"), (SAFE_TOP, "#FF3B3B")): dd.line((0, y, W, y), fill=col, width=6)
            crop = f.crop((0, CROP34[0], W, CROP34[1]))
            cell = Image.new("RGB", (540 + 20 + 540, 960 + 50), "#202020"); cell.paste(full.resize((540, 960)), (0, 50)); cell.paste(crop.resize((540, 720)), (560, 50 + 120))
            ImageDraw.Draw(cell).text((10, 8), f"t={t:.1f}s  full (cyan: crop y{CROP34[0]}-{CROP34[1]}, red: y{SAFE_TOP})  |  3:4 crop", font=F(28, "NanumGothic-ExtraBold.ttf"), fill="#FFFFFF")
            cells.append(cell)
        cols = 2; rows = math.ceil(len(cells) / cols); cw, ch = cells[0].size
        sh = Image.new("RGB", (cw * cols + 20 * (cols - 1), ch * rows), "#000000")
        for k, c in enumerate(cells): sh.paste(c, ((k % cols) * (cw + 20), (k // cols) * ch))
        sh.save(SHEET34); print(SHEET34); sys.exit()
    procs = int(a[a.index("--procs") + 1]) if "--procs" in a else 4
    print(json.dumps(render(procs), ensure_ascii=False))
