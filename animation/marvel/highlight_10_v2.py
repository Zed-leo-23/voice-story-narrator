"""마블 예습 10편 닥터 스트레인지: 대혼돈의 멀티버스 — 30초 완결판 쇼츠 v2 + 영어 자막 병기 (1080x1920, 약 30.5초, 새 녹음 없음).
7~9편 short_v2_en_sub 와 같은 포맷 (highlight_09_v2.py 를 그대로 따름). 본편 long_10.py 의 그림·시간표를 쓴다.
본편 녹음(marvel10_voice_soft.wav) 안에서 대사 10개만 골라, 실제 무음 경계(-48dB, 10ms)에서 잘라 0.1초 간격으로 이어 붙인다 (묵음만 단축).
훅: 첫 3초 '괴물을 보낸 건, 바로 완다였어!', 5~10초 '아메리카의 힘을 빼앗아 다른 우주로' (사건)
→ 스트레인지 '네 힘은 무서운 게 아니야 / 너 자신을 믿어 / 넌 할 수 있어' → 처음으로 스스로 힘을 다룸 → 완다를 원하던 우주로
→ 아이들이 겁에 질림 → 드디어 깨달음 → 스스로 나쁜 책을 없앰 (여운).
태그 없음 · 본편 유도 아웃트로/엔딩 카드 없음 · 로고 오른쪽 위 고정 · 한국어 2줄 훅 + 영문 훅 1줄 · 대사마다 영어 자막(40px, 한국어 68px 의 59%).
    python3 animation/marvel/highlight_10_v2.py [--plan] [--frames 1 7 20] [--sheet34] [--voice-only out.wav out_timeline.json] [--procs 4]
"""
import os, sys, math, json, time, wave, tempfile, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw
from multiprocessing import Pool
import highlight_09 as H
from highlight_09 import E, W, ART_Y, ART_H, LOGO_Y, TITLE_Y, SAFE_TOP, SAFE_BOTTOM, CROP34, F
import long_10
EP = long_10.EP; EP.layout = "short"
from cutengine import A

FPS, SR = 30, 44100
GAP, TAIL = 0.10, 0.60
EN = True                        # 이 파일은 영어 병기판 전용 (태그 없음, 영문 훅 + 영어 자막)
OUT = os.path.join(E.ROOT, "recordings", "marvel-10", "marvel10_short_v2_en_sub.mp4")
# (원본 시작, 원본 끝, 자막) — 원본 시각은 marvel10_voice_soft.wav 기준, 앞뒤 무음(-48dB) 경계에서 잰 값
SEGS = [
    (213.09, 215.85, "그래서 괴물을 보낸 건, 바로 완다였어!"),                      # 기: 반전 훅
    (216.82, 221.96, "완다는 아메리카의 힘을 빼앗아서 다른 우주로 가려고 했던 거야."),  # 5~10초: 사건
    (431.11, 434.85, "아메리카, 네 힘은 무서운 게 아니야."),                        # 승: 스트레인지의 한마디
    (435.03, 436.66, "너 자신을 믿어."),
    (436.88, 438.35, "넌 할 수 있어."),
    (443.00, 445.92, "그리고 처음으로, 자기 힘을 스스로 다뤘어!"),                  # 전: 처음으로 스스로
    (449.46, 452.56, "완다를 완다가 그토록 원하던 우주로 보내 줬어."),
    (457.56, 460.87, "두 아이는 완다를 보고 겁에 질려 뒤로 물러섰어."),
    (474.83, 476.15, "그리고 드디어 깨달았어."),                                    # 결: 여운
    (489.26, 492.88, "스스로 그 나쁜 책을 모든 우주에서 없애 버렸어."),
]
EN_HOOK = "Wanda sent the monster? The words that saved America"
EN_SUBS = [
    "So the one who sent the monster... was Wanda!",
    "Wanda wanted America's power to reach another universe.",
    "America, your power is nothing to be afraid of.",
    "Believe in yourself.",
    "You can do it.",
    "And for the first time, she controlled her own power!",
    "She sent Wanda to the universe Wanda wanted so much.",
    "The two boys saw Wanda and stepped back in fear.",
    "And at last, Wanda understood.",
    "She destroyed the evil book in every universe herself.",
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

TITLE = [[("괴물을 보낸 건 ", "#FFFFFF"), ("완다", "#FF5A4A"), ("였어?!", "#FFFFFF")],
         [("겁먹은 소녀를 바꾼 ", "#FFE033"), ("한마디", "#FFFFFF")]]
EP.keywords = ["완다였어!", "다른 우주로", "무서운 게", "믿어", "할 수", "스스로 다뤘어", "원하던 우주로", "겁에 질려", "깨달았어", "나쁜 책을"]   # 낱말 단위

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
LOGO_X = None
def ov():
    if OV: return OV
    global LOGO_X
    OV["logo"] = H.logo(); LOGO_X = W - OV["logo"].width - 48; OV["subs"] = [EP.short_sub(s[2]) for s in SEGS]
    if EN:      # 태그 없음 → 훅은 원래 크기(84/70), 그 아래 작은 영문 훅 1줄
        OV["title"] = fit_block(TITLE); OV["title_y"] = TITLE_Y; OV["title_min"] = LOGO_Y + OV["logo"].height + 4
        OV["en_hook"] = en_line_block(EN_HOOK, EN_HOOK_SIZE); OV["en_subs"] = [en_line_block(x, EN_SUB_SIZE) for x in EN_SUBS]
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
    # 위에서부터: 로고(오른쪽 위) → 2줄 훅 → 영문 훅 (모두 그림 위쪽, 그림을 가리지 않음)
    fr.alpha_composite(o["logo"], (LOGO_X, LOGO_Y))       # 로고: 오른쪽 위 고정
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

def voice_only(path, tl_path):
    """비명 검사용: 쇼츠와 똑같은 자리·똑같은 배율로 목소리만 이어 붙인 wav + 출력 시각 기준 대본(timeline 형식)."""
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", EP.voice, "-ac", "1", "-ar", str(SR), tmp], check=True)
    with wave.open(tmp) as w: v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    os.remove(tmp); n = int(DUR * SR); voice = np.zeros(n); fd = int(0.01 * SR)
    for o0, o1, a, b, _ in OUTS:
        seg = v[int(a * SR): int(b * SR)].copy(); seg[:fd] *= np.linspace(0, 1, fd); seg[-fd:] *= np.linspace(1, 0, fd)
        i = int(o0 * SR); voice[i:i + len(seg)] = seg[: n - i]
    voice = voice / np.max(np.abs(v)) * 0.9
    with wave.open(path, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((voice * 32767).astype(np.int16).tobytes())
    tl = {"duration": DUR, "scenes": [{"scene": 1, "start": 0.0, "end": DUR,
          "lines": [{"start": round(o0, 3), "end": round(o1, 3), "text": txt, "voice": "narrator"} for o0, o1, a, b, txt in OUTS]}]}
    json.dump(tl, open(tl_path, "w"), ensure_ascii=False, indent=1)
    return path, tl_path

def sheet34(ts=None, out=None):
    """3:4 크롭 검증 시트: 여러 순간(대사마다 1장 + 시작·끝)의 전체 화면에 크롭 창(y240~1680, 하늘색)·세이프존(290/1500, 빨강) 선,
    아래 줄에 실제로 크롭한 모습. 크롭 밖(0~240, 1680~1920)에 0 이 아닌 픽셀이 있으면 그 시각을 빨간 글씨로 적는다."""
    out = out or OUT.replace(".mp4", "_crop_3x4.png")
    ts = ts or [0.3] + [round((o0 + o1) / 2, 2) for o0, o1, *_ in OUTS] + [round(DUR - 0.05, 2)]
    sw = 216; full_h = round(1920 * sw / W); ch = round((CROP34[1] - CROP34[0]) * sw / W); per = 6; rows = math.ceil(len(ts) / per)
    rh = 34 + full_h + 30 + ch + 16
    sheet = Image.new("RGB", (per * (sw + 12) + 12, 48 + rows * rh + 40), "#202020"); d = ImageDraw.Draw(sheet); f = F(20, "NanumGothic-ExtraBold.ttf")
    d.text((12, 10), f"10편 쇼츠 v2 영어자막 · 3:4 크롭 검증 (y {CROP34[0]}~{CROP34[1]}) · 세이프존 {SAFE_TOP}~{SAFE_BOTTOM} · 길이 {DUR:.2f}s", font=f, fill="#FFE033")
    bad = []; ext = [9999, 0]
    for k, t in enumerate(ts):
        fr = frame(t); x = 12 + (k % per) * (sw + 12); y0 = 48 + (k // per) * rh; g = fr.copy(); gd = ImageDraw.Draw(g)
        a = np.asarray(fr).astype(int).max(axis=2); ys = np.where(a.max(axis=1) > 12)[0]
        out_px = int((a[:CROP34[0]] > 12).sum() + (a[CROP34[1]:] > 12).sum())
        if out_px: bad.append((t, out_px))
        ext = [min(ext[0], int(ys[0])), max(ext[1], int(ys[-1]))]
        for yy, col in ((CROP34[0], "#00E5FF"), (CROP34[1], "#00E5FF"), (SAFE_TOP, "#FF3B3B"), (SAFE_BOTTOM, "#FF3B3B")): gd.line((0, yy, W, yy), fill=col, width=6)
        sheet.paste(g.resize((sw, full_h), Image.LANCZOS), (x, y0 + 30))
        sheet.paste(fr.crop((0, CROP34[0], W, CROP34[1])).resize((sw, ch), Image.LANCZOS), (x, y0 + 30 + full_h + 26))
        d.text((x, y0 + 6), f"t={t:.2f}s", font=f, fill="#FFFFFF")
        d.text((x, y0 + 30 + full_h + 2), "3:4 크롭" + (f" 밖 {out_px}px!" if out_px else " OK"), font=f, fill="#FF5A4A" if out_px else "#7CFC4A")
    d.text((12, sheet.height - 32), f"그려진 내용 y범위 {ext[0]}~{ext[1]} (허용 {CROP34[0]}~{CROP34[1]}) · 크롭 밖 픽셀: " + ("없음" if not bad else str(bad)),
           font=f, fill="#7CFC4A" if not bad else "#FF5A4A")
    sheet.save(out); return out, ext, bad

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
    if "--sheet34" in a: print(sheet34()); sys.exit()
    if "--voice-only" in a: i = a.index("--voice-only"); print(voice_only(a[i + 1], a[i + 2])); sys.exit()
    if "--frames" in a:
        os.makedirs(od, exist_ok=True)
        for t in a[a.index("--frames") + 1:]: frame(float(t)).save(os.path.join(od, f"v2_{t}.png"))
        sys.exit()
    procs = int(a[a.index("--procs") + 1]) if "--procs" in a else 4
    print(json.dumps(render(procs), ensure_ascii=False))
