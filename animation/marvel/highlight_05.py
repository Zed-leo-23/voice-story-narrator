"""마블 예습 5편 어벤져스: 인피니티 워 — 본편에서 잘라 만든 하이라이트 쇼츠 (1080x1920, 60초 이내). 새 녹음 없음.
highlight_04.py 와 같은 방식: 본편과 같은 장면을 세로 화면으로 다시 그린다(192x108 원판에서 바로 확대).
구간: 문장 경계 '드디어 타노스가 나타났어!'(346.7s, 앞 무음) ~ '그렇게 소중한 돌을 그냥 준다고?'(398.7s) + 끝 2초 페이드아웃·본편 유도 문구.
세이프존: 로고·제목·자막·그림을 모두 SAFE_TOP(290) ~ SAFE_BOTTOM(1500) 안에 (유튜브 3:4 그리드 크롭 y240~1680 에서 안 잘림).
    python3 animation/marvel/highlight_05.py [--boxes] [--frames 0 30 53] [--crop34 0.5 20 53.5] [--procs 4]
"""
import os, sys, math, json, time, wave, tempfile, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import cutengine as E
import long_05
from multiprocessing import Pool

SAFE_TOP, SAFE_BOTTOM, CROP34 = E.SAFE_TOP, E.SAFE_BOTTOM, E.CROP34
W, H, FPS = 1080, 1920, E.FPS
T0 = 346.70            # '드디어 타노스가 나타났어!' 앞 무음 (소리는 346.90 부터)
T_LAST = 398.72        # '그렇게 소중한 돌을 그냥 준다고?' 끝
VOICE_END = 399.20     # 이 뒤 나레이션(다음 문장, 399.80s 부터)은 지운다
FADE = 2.0             # 마지막 페이드아웃 + 본편 유도 문구
T1 = VOICE_END + FADE
DUR = round(T1 - T0, 3)
OUT = os.path.join(E.ROOT, "recordings", "marvel-05", "marvel05_short.mp4")

# 레이아웃 (1080x1920 기준 px) — 전부 SAFE_TOP~SAFE_BOTTOM 안
LOGO_Y = SAFE_TOP + 6          # 로고 배지 위쪽
TITLE_Y = LOGO_Y + 96          # 제목 2줄
ART_Y, ART_H = 610, 607        # 그림 (16:9, 화면 가로 가득)
SUB_CY = 1372                  # 자막 중심 (아래 끝이 SAFE_BOTTOM 을 넘지 않게 자동 보정)
CTA_Y = 1010                   # 끝 문구 블록 위쪽
TITLE = [(88, [("타노스", "#C9A6FF"), (" vs ", "#FFFFFF"), ("히어로들!", "#7CFC4A")]),
         (76, [("인피니티 워 ", "#FFE033"), ("하이라이트", "#FFFFFF")])]
CTA = [("닥터 스트레인지는", "#FFFFFF"), ("왜 돌을 줬을까?", "#FFE033")]
CTA2 = "전체 이야기는 아래 관련 동영상에서!"
KEYWORDS = ["타노스", "히어로", "작전", "스파이더맨", "거미줄", "닥터 스트레인지", "마법 끈", "금빛 장갑", "조금만 더", "가모라", "스타로드", "아깝다",
            "아이언맨", "토니", "시간의 돌", "깜짝", "소중한 돌"]

EP = long_05.EP
EP.layout = "short"; EP.keywords = KEYWORDS
SUBS = []
for s in EP.S:                       # 그림을 가리지 않게: 긴 문장(3줄이 되는 것)은 쉼표에서 둘로 나눠 차례로 보여 준다
    if not (s[2] > T0 + 0.05 and s[1] < T_LAST - 0.05): continue
    t = s[3]; cs = [i for i, ch in enumerate(t) if ch == ","]
    if len(t) > 34 and cs:
        i = min(cs, key=lambda i: abs(i - len(t) / 2)); m = s[1] + (s[2] - s[1]) * (i + 1) / len(t)
        SUBS += [[s[0], s[1], m, t[: i + 1].strip()] + s[4:], [s[0], m, s[2], t[i + 1:].strip()] + s[4:]]
    else: SUBS.append(s)

def F(size, name="BlackHanSans-Regular.ttf"): return E.F(size, name)

def emoji(ch, size):
    f = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
    im = Image.new("RGBA", (136, 128), (0, 0, 0, 0)); ImageDraw.Draw(im).text((0, 0), ch, font=f, embedded_color=True)
    im = im.crop(im.getbbox()); return im.resize((round(im.width * size / im.height), size), Image.LANCZOS)

def logo():
    """엉뚱한 동화극장 로고 배지 (둥근 띠 + 별)."""
    f = F(50); txt = "엉뚱한 동화극장"; tw = f.getlength(txt); w, h = int(tw + 150), 78
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((2, 2, w - 3, h - 3), radius=36, fill="#3B1C7A", outline="#FFE033", width=5)
    for cx in (40, w - 40):                                      # 양쪽 별
        pts = [(cx + (22 if k % 2 == 0 else 9) * math.sin(k * math.pi / 5), h / 2 - (22 if k % 2 == 0 else 9) * math.cos(k * math.pi / 5)) for k in range(10)]
        d.polygon(pts, fill="#FFE033")
    d.text((w / 2, h / 2 + 2), txt, font=f, fill="#FFFFFF", stroke_width=4, stroke_fill="#1a0a3d", anchor="mm")
    return im

def text_block(lines, gap=16, stroke=9):
    hs = [sz for sz, _ in lines]; im = Image.new("RGBA", (W, sum(hs) + gap * len(lines) + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im); y = 4
    for sz, parts in lines:
        f = F(sz); x = (W - sum(f.getlength(p) for p, _ in parts)) / 2
        for p, c in parts: d.text((x, y), p, font=f, fill=c, stroke_width=stroke, stroke_fill="#000000"); x += f.getlength(p)
        y += sz + gap
    return im.crop((0, 0, W, y + 6))

def cta_block():
    a = text_block([(84, [CTA[0]]), (84, [CTA[1]])])
    f = F(56); hand = emoji("👉", 70); tw = f.getlength(CTA2); w = int(hand.width + 16 + tw)
    pill = Image.new("RGBA", (W, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(pill); x0 = (W - w) / 2
    d.rounded_rectangle((x0 - 30, 6, x0 + w + 30, 114), radius=54, fill="#E62117", outline="#FFFFFF", width=5)
    pill.alpha_composite(hand, (round(x0), 60 - hand.height // 2))
    d.text((x0 + hand.width + 16, 62), CTA2, font=f, fill="#FFFFFF", stroke_width=5, stroke_fill="#5a0000", anchor="lm")
    im = Image.new("RGBA", (W, a.height + 30 + 120), (0, 0, 0, 0)); im.alpha_composite(a, (0, 0)); im.alpha_composite(pill, (0, a.height + 30))
    return im

OV = {}
def overlays():
    if OV: return OV
    OV["logo"] = logo(); OV["title"] = text_block(TITLE); OV["cta"] = cta_block()
    OV["subs"] = [EP.short_sub(s[3]) for s in SUBS]
    return OV

def layout_boxes():
    """세이프존 검사용 (요소, 위 y, 아래 y)."""
    o = overlays(); sub_h = max(im.height for im in o["subs"])
    return [("logo", LOGO_Y, LOGO_Y + o["logo"].height), ("title", TITLE_Y, TITLE_Y + o["title"].height), ("art", ART_Y, ART_Y + ART_H),
            ("subtitle(max)", sub_cy(sub_h) - sub_h / 2, sub_cy(sub_h) + sub_h / 2), ("cta", CTA_Y, CTA_Y + o["cta"].height)]

def sub_cy(h): return min(SUB_CY, SAFE_BOTTOM - h / 2 - 6)

def frame(t):
    """t = 하이라이트 안 시간(0~DUR)."""
    o = overlays(); T = T0 + t
    fr = Image.new("RGBA", (W, H), "#000000")
    art = EP.art(T, W, ART_H); a = np.asarray(art)
    top = a[0:2].reshape(-1, 3).mean(0); bot = a[-2:].reshape(-1, 3).mean(0)
    oy = 46; band = np.zeros((ART_H + 2 * oy + 40, W, 3), np.float32)
    band[:oy] = top * (np.arange(oy) / oy)[:, None, None]
    nb = band.shape[0] - oy - ART_H; band[oy + ART_H:] = bot * (1 - np.arange(nb) / nb)[:, None, None]
    b = Image.fromarray(band.astype(np.uint8)); b.paste(art, (0, oy)); fr.paste(b, (0, ART_Y - oy))
    for i, s in enumerate(SUBS):
        if s[1] <= T < s[2]:
            im = o["subs"][i]; kk = (T - s[1]) / 0.15
            if kk < 1: sc = 1 + 0.12 * math.sin(math.pi * kk); im = im.resize((round(im.width * sc), round(im.height * sc)), Image.BILINEAR)
            cy = sub_cy(im.height); fr.alpha_composite(im, (round(W / 2 - im.width / 2), round(cy - im.height / 2))); break
    # 끝 FADE 초: 그림·자막은 어둡게 사라지고, 궁금증 + 본편 유도 문구가 떠오른다
    tf = t - (DUR - FADE)
    if tf > 0:
        k = min(1, tf / FADE)
        fr.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, round(255 * min(1, 0.35 + 0.65 * k)))))
        ca = min(1, tf / 0.35); cta = o["cta"]
        if ca < 1:
            sc = 0.85 + 0.15 * ca; cta = cta.resize((round(cta.width * sc), round(cta.height * sc)), Image.BILINEAR)
            al = np.asarray(cta).copy(); al[..., 3] = (al[..., 3] * ca).astype(np.uint8); cta = Image.fromarray(al)
        fr.alpha_composite(cta, (round(W / 2 - cta.width / 2), round(CTA_Y + o["cta"].height / 2 - cta.height / 2)))
    hy = TITLE_Y - (1 - min(1, t / 0.4)) ** 3 * 60                         # 제목은 처음에 살짝 내려와 멈춘다 (항상 SAFE_TOP 아래)
    fr.alpha_composite(o["logo"], ((W - o["logo"].width) // 2, LOGO_Y))
    fr.alpha_composite(o["title"], (0, round(max(hy, LOGO_Y + o["logo"].height + 4))))
    return fr.convert("RGB")

def render_chunk(args):
    i, f0, f1, path = args
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", "-g", "60", path], stdin=subprocess.PIPE)
    for fi in range(f0, f1): p.stdin.write(frame(fi / FPS).tobytes())
    p.stdin.close(); p.wait(); return i

def audio(path):
    """긴 영상과 같은 믹스(나레이션+BGM+효과음, 더킹 -12dB)를 다시 만들되 VOICE_END 뒤 나레이션은 지우고, 끝 FADE 초 페이드아웃."""
    tmp = tempfile.mkdtemp(); v = os.path.join(tmp, "v.wav")
    with wave.open(EP.voice) as w: prm = w.getparams(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).copy()
    ch = prm.nchannels; sr = prm.framerate; x = x.reshape(-1, ch)
    i = int(VOICE_END * sr); r = int(0.05 * sr)
    x[i - r:i] = (x[i - r:i] * np.linspace(1, 0, r)[:, None]).astype(np.int16); x[i:] = 0
    with wave.open(v, "wb") as w: w.setparams(prm); w.writeframes(x.tobytes())
    full = os.path.join(tmp, "full.wav"); orig = EP.voice; EP.voice = v
    try: EP.mix_audio(full)
    finally: EP.voice = orig
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{T0:.3f}", "-t", f"{DUR:.3f}", "-i", full,
                    "-af", f"afade=t=in:d=0.08,afade=t=out:st={DUR - FADE:.3f}:d={FADE:.3f}", path], check=True)

def render(procs=4):
    t0 = time.time(); n = round(DUR * FPS); tmp = tempfile.mkdtemp(); step = math.ceil(n / procs)
    jobs = [(k, k * step, min(n, (k + 1) * step), os.path.join(tmp, f"c{k}.mp4")) for k in range(procs)]
    overlays()
    with Pool(procs) as pool: pool.map(render_chunk, jobs)
    lst = os.path.join(tmp, "l.txt"); open(lst, "w").write("".join(f"file '{j[3]}'\n" for j in jobs))
    vid = os.path.join(tmp, "v.mp4"); subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vid], check=True)
    aud = os.path.join(tmp, "a.wav"); audio(aud)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", vid, "-i", aud, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                    "-movflags", "+faststart", "-t", f"{DUR:.3f}", OUT], check=True)
    return OUT, n, round(time.time() - t0, 1)

if __name__ == "__main__":
    a = sys.argv; od = os.environ.get("OUTDIR", ".")
    if "--boxes" in a:
        for b in layout_boxes(): print(b, "OK" if SAFE_TOP <= b[1] and b[2] <= SAFE_BOTTOM else "OUT")
        sys.exit()
    if "--frames" in a or "--crop34" in a:
        os.makedirs(od, exist_ok=True); key = "--frames" if "--frames" in a else "--crop34"
        for t in a[a.index(key) + 1:]:
            if t.startswith("--"): break
            f = frame(float(t)); f.save(os.path.join(od, f"hl_full_{t}.png"))
            if key == "--crop34": f.crop((0, CROP34[0], W, CROP34[1])).save(os.path.join(od, f"hl_crop34_{t}.png"))
        sys.exit()
    procs = int(a[a.index("--procs") + 1]) if "--procs" in a else 4
    print(json.dumps(render(procs), ensure_ascii=False))
