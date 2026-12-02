"""Make a vertical (1080x1920) short (or, with "layout": "long", a 1920x1080 video) from a story recording + pixel scene GIFs.

    python3 scripts/make_short.py animation/marvel/short-01.json

The plan JSON names the recording folder (recordings/<id>/ with the .wav and
timeline.json from download_story.py), the title lines, and for each timeline
scene the GIFs to show. A scene's GIF list may switch at a word: ["s01.gif",
["사이클롭스", "s02_cyclops.gif"], ...] switches when the narration reaches that
word (timed by its share of the scene's characters). Subtitles come from the
timeline's text, a sentence (or half of a long one) at a time.
"""

import glob
import json
import os
import re
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(ROOT, "animation", "fonts")
# layouts: "short" = vertical 1080x1920 with a title on top; "long" = 1920x1080, the scene fills the screen
LAYOUTS = {
    "short": dict(W=1080, H=1920, ART_Y=560, ART_H=960, SUB_Y=1560, SUB_SIZE=68, SUB_BOX=False),
    "long": dict(W=1920, H=1080, ART_Y=0, ART_H=1080, SUB_Y=950, SUB_SIZE=58, SUB_BOX=True),
}
W, H, ART_Y, ART_H, SUB_Y, SUB_SIZE, SUB_BOX = 1080, 1920, 560, 960, 1560, 68, False


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


def text_center(d, y, parts, f, stroke=8):
    """parts: [(text, fill)] drawn on one line, centred."""
    widths = [d.textlength(t, font=f) for t, _ in parts]
    x = (W - sum(widths)) / 2
    for (t, fill), w in zip(parts, widths):
        d.text((x, y), t, font=f, fill=fill, stroke_width=stroke, stroke_fill="#000000")
        x += w


def header_png(plan, path):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if plan.get("layout") == "long":                 # a small label top-left instead of a big title
        f = font("NanumGothic-ExtraBold.ttf", 34)
        d.text((40, 30), plan.get("footer", ""), font=f, fill="#ffffff", stroke_width=4, stroke_fill="#000000")
        img.save(path)
        return
    y = 90
    for line in plan["title"]:
        f = font("BlackHanSans-Regular.ttf", line.get("size", 96))
        text_center(d, y, [(p[0], p[1]) for p in line["parts"]], f)
        y += line.get("size", 96) + 26
    f = font("NanumGothic-ExtraBold.ttf", 40)
    text_center(d, H - 120, [(plan.get("footer", ""), "#bbbbbb")], f, stroke=4)
    img.save(path)


def subtitle_png(text, path):
    img = Image.new("RGBA", (W, 300), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = font("BlackHanSans-Regular.ttf", SUB_SIZE)
    lines = wrap(text, d, f, W - (400 if SUB_BOX else 120))
    step = int(SUB_SIZE * 1.24)
    y = 150 - len(lines) * step // 2
    if SUB_BOX:
        wmax = max(d.textlength(ln, font=f) for ln in lines)
        d.rounded_rectangle(((W - wmax) / 2 - 30, y - 14, (W + wmax) / 2 + 30, y + len(lines) * step + 10), 18, fill=(0, 0, 0, 150))
    for ln in lines:
        text_center(d, y, [(ln, "#ffffff")], f, stroke=6)
        y += step
    img.save(path)


def wrap(text, d, f, maxw):
    words, lines, cur = text.split(" "), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def sentences(text):
    out = []
    raw = []
    for s in re.split(r"(?<=[.!?])\s+", text.strip()):   # "펑! 하고 ..." stays one sentence
        if raw and (re.match(r"(하고|하며|하는|하면서)\b", s) or len(raw[-1]) < 6):
            raw[-1] += " " + s
        else:
            raw.append(s)
    for s in raw:
        if len(s) > 34 and "," in s:                 # long: split at the comma nearest the middle
            cuts = [m.start() for m in re.finditer(",", s)]
            c = min(cuts, key=lambda i: abs(i - len(s) / 2))
            out += [s[: c + 1].strip(), s[c + 1 :].strip()]
        else:
            out.append(s)
    return [s for s in out if s]


def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def main(plan_path):
    plan = json.load(open(plan_path, encoding="utf-8"))
    global W, H, ART_Y, ART_H, SUB_Y, SUB_SIZE, SUB_BOX
    L = LAYOUTS[plan.get("layout", "short")]
    W, H, ART_Y, ART_H, SUB_Y, SUB_SIZE, SUB_BOX = (L[k] for k in ("W", "H", "ART_Y", "ART_H", "SUB_Y", "SUB_SIZE", "SUB_BOX"))
    base = os.path.dirname(os.path.abspath(plan_path))
    rec = os.path.join(ROOT, "recordings", plan["story"])
    tl = json.load(open(os.path.join(rec, "timeline.json"), encoding="utf-8"))
    wav = [p for p in glob.glob(os.path.join(rec, "*.wav"))][0]
    duration = tl["duration"]

    # --- what to show when: [start, end, gif]
    shots, subs = [], []
    for sc in tl["scenes"]:
        cues = plan["scenes"][str(sc["scene"])]
        # characters of the scene's text mapped to time
        pieces = [(l["start"], l["end"], l["text"]) for l in sc["lines"]]
        full = " ".join(p[2] for p in pieces)

        def time_at(ci):
            k = 0
            for s, e, t in pieces:
                if ci <= k + len(t):
                    return s + (e - s) * max(0, ci - k) / max(1, len(t))
                k += len(t) + 1
            return pieces[-1][1]

        switches = [(sc["start"], cues[0])]
        for word, gif in cues[1:]:
            i = full.find(word)
            if i < 0:
                raise SystemExit(f"scene {sc['scene']}: '{word}' not in narration")
            switches.append((time_at(i), gif))
        for i, (t, gif) in enumerate(switches):
            shots.append([t, switches[i + 1][0] if i + 1 < len(switches) else None, gif])
        for s, e, t in pieces:
            parts = sentences(t)
            total = sum(len(p) for p in parts)
            k = 0
            for p in parts:
                a = s + (e - s) * k / total
                k += len(p)
                subs.append([a, s + (e - s) * k / total, p])
    for i, sh in enumerate(shots):           # each shot lasts until the next one
        sh[1] = shots[i + 1][0] if i + 1 < len(shots) else duration
    shots[0][0] = 0.0
    if plan.get("shots_out"):                           # 장면 시간표를 남긴다 (효과음 맞추기·확인용)
        json.dump(shots, open(os.path.join(rec, plan["shots_out"]), "w", encoding="utf-8"), ensure_ascii=False)

    tmp = tempfile.mkdtemp(prefix="short_")
    header = os.path.join(tmp, "header.png")
    header_png(plan, header)

    # --- one clip per shot: the GIF looped, scaled up with sharp pixels, on the black page
    clips = []
    for i, (a, b, gif) in enumerate(shots):
        out = os.path.join(tmp, f"shot{i:02d}.mp4")
        g = Image.open(os.path.join(base, gif))
        scale = min(W // g.width, ART_H // g.height)
        sw, sh = g.width * scale, g.height * scale
        run(["ffmpeg", "-y", "-ignore_loop", "0", "-i", os.path.join(base, gif), "-t", f"{b - a:.3f}",
             "-vf", f"scale={sw}:{sh}:flags=neighbor,pad={W}:{H}:{(W - sw) // 2}:{ART_Y + (ART_H - sh) // 2}:black,fps=30,format=yuv420p",
             "-an", out])
        clips.append(out)
    listf = os.path.join(tmp, "list.txt")
    open(listf, "w").write("".join(f"file '{c}'\n" for c in clips))
    body = os.path.join(tmp, "body.mp4")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", listf, "-c", "copy", body])

    # --- header and subtitles as image overlays, then the voice
    inputs, filt, last = ["-i", body, "-i", header], "[0][1]overlay=0:0[v0]", "v0"
    for i, (a, b, t) in enumerate(subs):
        p = os.path.join(tmp, f"sub{i:02d}.png")
        subtitle_png(t, p)
        inputs += ["-i", p]
        filt += f";[{last}][{i + 2}]overlay=0:{SUB_Y - 150}:enable='between(t,{a:.2f},{b:.2f})'[v{i + 1}]"
        last = f"v{i + 1}"
    out = os.path.join(rec, plan["out"])
    vi = len(subs) + 2                                   # the voice's input index
    audio = ["-i", wav]
    amap = f"{vi}:a"
    if plan.get("bgm"):                                  # music far below the voice, ducked further while it talks
        audio += ["-stream_loop", "-1", "-i", os.path.join(ROOT, plan["bgm"])]
        vol = plan.get("bgm_volume", 0.12)
        filt += (f";[{vi}:a]aformat=sample_rates=44100:channel_layouts=mono,asplit=2[vo][sc]"
                 f";[{vi + 1}:a]aformat=sample_rates=44100:channel_layouts=mono,volume={vol},atrim=0:{duration:.2f}[m]"
                 f";[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[md]"
                 f";[vo][md]amix=inputs=2:duration=first:normalize=0,afade=t=out:st={duration - 2:.2f}:d=2[a]")
        amap = "[a]"
    run(["ffmpeg", "-y", *inputs, *audio, "-filter_complex", filt, "-map", f"[{last}]", "-map", amap,
         "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-t", f"{duration:.2f}", out])
    print(out)
    if plan.get("thumbnail"):
        thumb = os.path.join(rec, os.path.splitext(plan["out"])[0] + " 썸네일.png")
        thumbnail(plan["thumbnail"], base, thumb)
        print(thumb)


def thumbnail(t, base, path):
    """1280x720: a pixel scene filling the frame, big outlined title lines on top."""
    TW, TH = 1280, 720
    g = Image.open(os.path.join(base, t["scene"]))
    g.seek(t.get("frame", 0))
    g = g.convert("RGBA")
    s = max(TW / g.width, TH / g.height)
    g = g.resize((round(g.width * s), round(g.height * s)), Image.NEAREST)
    img = Image.new("RGBA", (TW, TH), "black")
    img.paste(g, ((TW - g.width) // 2, (TH - g.height) // 2))
    shade = Image.new("RGBA", (TW, TH), (0, 0, 0, 0))
    ImageDraw.Draw(shade).rectangle((0, 0, TW, 250), fill=(0, 0, 0, 120))
    img = Image.alpha_composite(img, shade)
    d = ImageDraw.Draw(img)
    y = 24
    for line in t["lines"]:
        f = font("BlackHanSans-Regular.ttf", line.get("size", 110))
        parts = line["parts"]
        widths = [d.textlength(p[0], font=f) for p in parts]
        x = (TW - sum(widths)) / 2 if line.get("align", "c") == "c" else 40
        for (txt, col), w in zip(parts, widths):
            d.text((x, y), txt, font=f, fill=col, stroke_width=10, stroke_fill="#000000")
            x += w
        y += line.get("size", 110) + 14
    img.convert("RGB").save(path)


if __name__ == "__main__":
    main(sys.argv[1])
