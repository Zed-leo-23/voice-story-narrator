"""마블 예습 11편 블랙 팬서: 와칸다 포에버 — 30초 완결판 쇼츠 v2 + 영어 자막 병기 (1080x1920, 새 녹음 없음).
7~9편 *_short_v2_en_sub.mp4 와 같은 형식: 시리즈 태그 없음 · 2줄 한국어 훅 + 작은 영문 훅 1줄 · 대사마다 한국어 자막 + 그 아래 작은 영어 자막.
본편 녹음(full_story_calm.wav, 외침 1곳만 -5dB)·75컷 안에서 기승전결 대사 13개만 골라, 실제 무음 경계(-42dB)에서 잘라 0.1초 간격으로 이어 붙인다.
  0~4초  : '슈리는 창을 들어 올렸어. / 엄마의 복수를 할 수 있는 순간이었지.' (반전 질문 훅: 복수할까?)
  5~10초 : 티찰라와의 이별 → '네이머는 바닷물을 몰고 와칸다로 쳐들어왔지.' (사건 전환)
  → 엄마까지 잃고 혼자 → 새 블랙 팬서 → 네이머를 쓰러뜨림 → 엄마의 목소리 → 창을 내림 → '그게 진짜 왕의 마음이었지.' (여운)
본편 유도 문구·엔딩 카드 없음. 끝은 1.2초 여운(마지막 그림 + 소리만 천천히 사라짐).
로고는 오른쪽 위 고정. 로고·훅·자막 모두 y 290~1680 안 (3:4 크롭 y240~1680, 제목은 y290 아래).
    python3 animation/marvel/highlight_11_v2.py [--plan] [--safe] [--frames 1 7 20] [--sheet34] [--procs 4]
"""
import os, sys, math, json, time, wave, tempfile, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw
from multiprocessing import Pool
import highlight_08 as H                     # 쇼츠 공통 도구(로고·글자 덩어리·자막 위치·세이프존 상수)만 빌려 쓴다
from highlight_08 import E, W, ART_Y, ART_H, LOGO_Y, TITLE_Y, SAFE_TOP, SAFE_BOTTOM, CROP34, F
from cutengine import A
import long_11
EP = long_11.EP; EP.layout = "short"

FPS, SR = 30, 44100
GAP, TAIL = 0.10, 1.20
OUT = os.path.join(E.ROOT, "recordings", "marvel-11", "marvel11_short_v2_en_sub.mp4")
SHEET34 = os.path.join(E.ROOT, "recordings", "marvel-11", "marvel11_short_v2_en_sub_crop_3x4.png")
# (원본 시작, 원본 끝, 한국어 자막, 영어 자막) — full_story_calm.wav 기준, 앞뒤 무음(-42dB) 경계
SEGS = [
    (404.39, 406.16, "슈리는 창을 들어 올렸어.", "Shuri raised her spear."),                                      # 기: 반전 질문 훅
    (406.96, 409.50, "엄마의 복수를 할 수 있는 순간이었지.", "It was her chance to avenge her mom."),
    (109.94, 112.68, "티찰라 왕은 하늘나라로 떠나고 말았어.", "King T'Challa passed away."),                       # 되돌아보기
    (296.89, 299.95, "네이머는 바닷물을 몰고 와칸다로 쳐들어왔지.", "Namor brought the sea to attack Wakanda."),   # 5~10초: 사건 전환
    (311.76, 313.36, "오빠에 이어 엄마까지.", "First her brother, then her mom."),
    (314.04, 315.60, "슈리는 혼자 남았어.", "Shuri was left all alone."),
    (347.50, 349.84, "그리고 새로운 블랙 팬서가 되었지.", "And she became the new Black Panther."),               # 승
    (400.74, 403.11, "결국 슈리가 네이머를 쓰러뜨렸어.", "In the end, Shuri defeated Namor."),
    (410.33, 413.02, "그런데 슈리 귓가에 엄마의 목소리가 떠올랐어.", "But then she heard her mom's voice."),          # 전: 엄마의 목소리
    (413.50, 417.20, "복수만 쫓다 보면, 그 마음이 너를 삼켜 버린단다.", "If you only chase revenge, it will swallow you."),
    (417.90, 419.17, "슈리는 창을 내렸어.", "Shuri lowered her spear."),
    (438.09, 440.20, "슈리는 복수 대신 평화를 골랐어.", "Shuri chose peace over revenge."),                        # 결: 여운
    (440.79, 442.54, "그게 진짜 왕의 마음이었지.", "That was the heart of a true king."),
]
TITLE = [[("오빠도 엄마도 ", "#FFFFFF"), ("잃은 슈리", "#C9A6FF")],
         [("복수", "#FF5A5A"), (" vs ", "#FFFFFF"), ("평화", "#7CFC4A"), (", 그 선택은?", "#FFE033")]]
EN_HOOK = "She lost everyone. Revenge or peace?"
EN_FONT, EN_HOOK_SIZE, EN_SUB_SIZE, EN_COL = "NanumGothic-ExtraBold.ttf", 36, 40, "#ECECEC"   # 한국어 자막 68px 의 약 59%
LOGO_SCALE, LOGO_MARGIN = 0.78, 36
EP.keywords = ["창을", "엄마의 복수를", "티찰라", "네이머는", "엄마까지", "혼자", "블랙 팬서가", "쓰러뜨렸어", "엄마의 목소리가", "삼켜", "평화를", "진짜 왕의"]

OUTS = []; t = 0.0
for a, b, ko, en in SEGS: OUTS.append((t, t + (b - a), a, b, ko, en)); t += (b - a) + GAP
DUR = round(OUTS[-1][1] + TAIL, 3)

ART_AT = {10: 418.30}      # 그림만 다음 컷에서: '슈리는 창을 내렸어' 소리는 417.90 부터지만 창을 내린 그림(컷 55)은 418.24 부터
def src_time(t):
    T, i = _src_time(t)
    if i in ART_AT and T < ART_AT[i]: T = ART_AT[i] + max(0.0, t - OUTS[i][0])
    return T, i
def _src_time(t):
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
    """대사 13개를 0.1초 간격으로 잇고(이음새 10ms 페이드), BGM 은 계속 흐르며 대사 아래로 -12dB, 대사가 바뀔 때 작은 '뽀옹'."""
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
        ts = [0.5, 3.0, 7.0, 11.0, 15.5, 20.5, 25.5, DUR - 0.6]; cells = []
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
