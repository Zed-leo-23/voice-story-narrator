"""Turn finished still cuts + the narration into a video (no GPU, just ffmpeg).

    python3 animation/make_video.py tiger-persimmon --audio full_story.wav
    python3 animation/make_video.py tiger-persimmon --audio full_story.wav --shots 1,2   # quick test

Order: channel card ("엉뚱한 동화극장") -> title card -> the story, shot by shot.
The narration already opens with "엉뚱한 동화극장, 오늘의 이야기는 <title>.", so the two
opening cards are timed to those words (found from the pauses in the audio).

  cuts folder (default animation/manual/<id>):
    shot_01.png ... shot_NN.png   one picture per shot (from the Gemini app)
    opening_channel.png           picture behind the channel name (optional)
    opening_title.png             picture behind the story title (optional)
  The channel name and the title are drawn on top as animated text, so the
  pictures should have no writing on them. Missing opening pictures fall back
  to the last / first shot.

Each shot is shown from its start to its end time (stories/<id>.json) with a slow
camera move picked from its "motion" note, shots cross-fade, and every spoken line
is shown as a subtitle (narration white, characters' lines yellow).
The channel logo (animation/branding/logo.png) sits fixed in the top-right corner of every video.
Writes animation/out/<id>/<id>.mp4 (1920x1080, 30 fps).

The Gemini app puts a small sparkle mark near the bottom-right corner of free
pictures, so every picture is first cropped to its top-left 88% (same 16:9 shape).
"""
import argparse, json, math, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1920, 1080, 30
FADE = 0.6  # seconds of cross-fade between shots
KEEP = 0.88  # share of width/height kept from the top-left (drops the corner mark)
CHANNEL = "엉뚱한 동화극장"
FONT_DIR = "/usr/share/fonts/truetype/nanum"  # apt install fonts-nanum
TITLE_FONT = os.path.join(FONT_DIR, "NanumSquareRoundEB.ttf")
SUB_FONT = "NanumSquareRound ExtraBold"
NARRATOR = {"해설", "narrator"}
# Channel logo, always fixed in the top-right corner of every video (the channel owner's rule).
LOGO = os.path.join(HERE, "branding", "logo.png")
LOGO_WIDTH, LOGO_MARGIN = 300, 36


# ---------- camera ----------

def camera(motion: str, t: float):
    """t goes 0 -> 1 over the shot. Returns (zoom, cx, cy): zoom >= 1, centre of the view in 0..1."""
    m = motion.lower()
    ease = 0.5 - 0.5 * math.cos(math.pi * t)
    zoom, cx, cy = 1.04, 0.5, 0.5
    if "zoom out" in m:
        zoom = 1.14 - 0.10 * ease
    elif "zoom in" in m or "push in" in m:
        zoom = 1.02 + (0.12 if "push" in m else 0.09) * ease
    if "pan" in m:
        # Small zoom: a wide pan pushed characters near the edge out of the frame.
        zoom = max(zoom, 1.08)
        span = 0.5 - 0.5 / zoom  # how far the centre can move each way
        if "down" in m:
            cy = 0.5 + span * (2 * ease - 1)
        elif "right" in m:
            cx = 0.5 + span * (2 * ease - 1)
        else:
            cx = 0.5 - span * (2 * ease - 1)
    if "shake" in m:
        zoom = max(zoom, 1.06)
        cx += 0.004 * math.sin(t * 90)
        cy += 0.003 * math.sin(t * 130 + 1)
    return zoom, cx, cy


# ---------- animated title text ----------

def text_card(lines, font_path: str):
    """[(text, size, fill)] -> one RGBA picture, lines centred, thick dark outline and a soft shadow."""
    from PIL import Image, ImageDraw, ImageFilter, ImageFont

    fonts = [ImageFont.truetype(font_path, size) for _, size, _ in lines]
    boxes = [f.getbbox(t, stroke_width=max(6, size // 9)) for (t, size, _), f in zip(lines, fonts)]
    gap = 18
    w = max(b[2] - b[0] for b in boxes) + 60
    h = sum(b[3] - b[1] for b in boxes) + gap * (len(lines) - 1) + 60
    text = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(text)
    y = 30
    for (t, size, fill), f, b in zip(lines, fonts, boxes):
        x = (w - (b[2] - b[0])) // 2 - b[0]
        d.text((x, y - b[1]), t, font=f, fill=fill, stroke_width=max(6, size // 9), stroke_fill=(59, 35, 20))
        y += b[3] - b[1] + gap
    shadow = Image.new("RGBA", (w, h))
    shadow.putalpha(text.getchannel("A").point(lambda a: a * 0.45).filter(ImageFilter.GaussianBlur(8)))
    # A soft see-through band behind the words, so they read on any picture.
    pad = 40
    out = Image.new("RGBA", (w + 2 * pad, h + 2 * pad))
    band = Image.new("RGBA", out.size)
    ImageDraw.Draw(band).rounded_rectangle((0, 0, out.width - 1, out.height - 1), radius=60, fill=(40, 28, 20, 120))
    out.alpha_composite(band.filter(ImageFilter.GaussianBlur(6)))
    out.alpha_composite(shadow, (pad + 12, pad + 12))
    out.alpha_composite(text, (pad, pad))
    return out


def pop(t: float) -> float:
    """Scale for a bouncy pop-in over the first 0.55 s, then a slow breathe."""
    if t < 0.55:
        x = t / 0.55
        c = 1.9
        return max(0.01, 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2)
    return 1 + 0.015 * math.sin((t - 0.55) * 2.4)


# ---------- one shot ----------

def render_shot(src: str, motion: str, seconds: float, out: str, card=None, card_y: float = 0.5) -> None:
    """Draw every frame with PIL (smooth sub-pixel moves) and pipe them into ffmpeg."""
    from PIL import Image

    im = Image.open(src).convert("RGB")
    w, h = im.size
    im = im.crop((0, 0, round(w * KEEP), round(h * KEEP)))
    # Work on a 2x canvas so slow moves don't jitter by whole pixels.
    big = im.resize((W * 2, H * 2), Image.LANCZOS)
    frames = max(1, round(seconds * FPS))
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium",
                           "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(frames):
        zoom, cx, cy = camera(motion, i / max(1, frames - 1))
        vw, vh = W * 2 / zoom, H * 2 / zoom
        x0 = min(max(cx * W * 2 - vw / 2, 0), W * 2 - vw)
        y0 = min(max(cy * H * 2 - vh / 2, 0), H * 2 - vh)
        frame = big.transform((W, H), Image.EXTENT, (x0, y0, x0 + vw, y0 + vh), Image.BILINEAR)
        if card is not None:
            t = (i / FPS) - 0.25  # let the picture settle for a moment first
            if t > 0:
                s = pop(t)
                c = card.resize((max(1, round(card.width * s)), max(1, round(card.height * s))), Image.BICUBIC)
                frame = frame.convert("RGBA")
                frame.alpha_composite(c, (W // 2 - c.width // 2, round(H * card_y) - c.height // 2))
                frame = frame.convert("RGB")
        ff.stdin.write(frame.tobytes())
    ff.stdin.close()
    if ff.wait():
        raise SystemExit(f"ffmpeg failed on {src}")


# ---------- timing from the audio ----------

def pauses(audio: str) -> list[float]:
    """Middles of the quiet gaps in the narration (where sentences and phrases end)."""
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", audio, "-af", "silencedetect=n=-35dB:d=0.2", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    return [(s + e) / 2 for s, e in zip(starts, ends)]


def time_at(line: dict, index: int, gaps: list[float]) -> float:
    """When the narrator reaches character `index` of the line: share of letters, snapped to the nearest pause."""
    text = line["text"]
    spoken = lambda s: len(re.sub(r"[\s,.!?~…'\"]", "", s))
    guess = line["start"] + (line["end"] - line["start"]) * spoken(text[:index]) / max(1, spoken(text))
    near = [g for g in gaps if line["start"] < g < line["end"] + 0.4 and abs(g - guess) < 1.5]
    return min(near, key=lambda g: abs(g - guess)) if near else guess


def wrap(text: str, width: int = 22) -> str:
    """Break a long subtitle into two lines near the middle, at a space."""
    if len(text) <= width:
        return text
    mid = len(text) // 2
    spaces = [i for i, ch in enumerate(text) if ch == " "]
    if not spaces:
        return text
    cut = min(spaces, key=lambda i: abs(i - mid) - (3 if text[i - 1] in ",." else 0))
    return text[:cut] + r"\N" + text[cut + 1:]


def subtitles(lines: list[dict], gaps: list[float], skip_until: float = 0.0):
    """Every line -> [(start, end, text, is_narrator)], one sentence (or half a long one) at a time."""
    subs = []
    for line in lines:
        text = line["text"].strip()
        # sentence ends; long sentences also split at a comma
        parts, pos = [], 0
        for m in re.finditer(r"[.?!]+(?=\s)|,(?=\s)", text + " "):
            end = m.end()
            chunk = text[pos:end].strip()
            if m.group().startswith(",") and len(chunk) < 14:
                continue  # short phrase: keep it with what follows
            parts.append((pos, end))
            pos = end
        if pos < len(text):
            parts.append((pos, len(text)))
        for a, b in parts:
            start = line["start"] if a == 0 else time_at(line, a, gaps)
            end = line["end"] if b >= len(text) else time_at(line, b, gaps)
            chunk = text[a:b].strip()
            if end <= skip_until or not chunk:
                continue
            subs.append((max(start, skip_until), end, chunk, line.get("speaker") in NARRATOR))
    return subs


def ass_file(subs, shift: float, path: str, style: dict | None = None) -> None:
    style = style or {}
    size = int(style.get("size", 74))
    bgr = lambda h, d: "&H00" + (h[5:7] + h[3:5] + h[1:3]).upper() if isinstance(h, str) and len(h) == 7 else d
    narr, talk = bgr(style.get("narr"), "&H00FFFFFF"), bgr(style.get("talk"), "&H0060E6FF")
    def ts(t):
        t = max(0.0, t)
        return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"

    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Narr,{SUB_FONT},{size},{narr},{narr},&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,6,2,2,80,80,56,1
Style: Talk,{SUB_FONT},{size},{talk},{talk},&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,6,2,2,80,80,56,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(head)
        for start, end, text, narr in subs:
            f.write(f"Dialogue: 0,{ts(start + shift)},{ts(end + shift - 0.05)},{'Narr' if narr else 'Talk'},,0,0,0,,"
                    f"{{\\fad(120,120)}}{wrap(text)}\n")


def logo_with_halo(src: str, out: str) -> str:
    """Logo with a soft white rim, so the teal letters read on dark night skies too."""
    from PIL import Image, ImageFilter

    logo = Image.open(src).convert("RGBA")
    pad = 32
    canvas = Image.new("RGBA", (logo.width + 2 * pad, logo.height + 2 * pad))
    rim = Image.new("L", canvas.size)
    rim.paste(logo.getchannel("A").point(lambda a: 255 if a > 40 else 0), (pad, pad))
    rim = rim.filter(ImageFilter.MaxFilter(29)).filter(ImageFilter.GaussianBlur(5)).point(lambda a: int(a * 0.85))
    canvas.paste(Image.new("RGBA", canvas.size, (255, 255, 255, 255)), (0, 0), rim)
    canvas.alpha_composite(logo, (pad, pad))
    canvas.save(out)
    return out


# ---------- which picture goes where ----------

def load_plan(cuts: str, data: dict) -> dict:
    """cuts.json in the cuts folder says which picture(s) each shot uses, e.g.
        {"opening": {"channel": "a.png", "title": "b.png"},
         "shots": {"1": "shot_01-02.png", "2": "shot_01-02.png", "7": ["shot_07.png", "shot_09.png"]}}
    Shots not listed use shot_NN.png. Two shots on the same picture play as one long move;
    a list splits the shot between the pictures at a sentence end, or where the words in
    {"image": "x.png", "from": "흐흐"} are spoken."""
    path = os.path.join(cuts, "cuts.json")
    given = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
    shots = {}
    for s in data["shots"]:
        p = given.get("shots", {}).get(str(s["shot"]), f"shot_{s['shot']:02d}.png")
        shots[s["shot"]] = p if isinstance(p, list) else [p]
    name = lambda g: g["image"] if isinstance(g, dict) else g
    last, first = name(shots[data["shots"][-1]["shot"]][-1]), name(shots[data["shots"][0]["shot"]][0])
    opening = {"channel": "opening_channel.png", "title": "opening_title.png"}
    opening.update(given.get("opening", {}))
    for k, fallback in (("channel", last), ("title", first)):
        if not os.path.exists(os.path.join(cuts, opening[k])):
            opening[k] = fallback
    return {"shots": shots, "opening": opening}


# ---------- main ----------

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("story")
    ap.add_argument("--audio", required=True, help="the narration (full_story.wav)")
    ap.add_argument("--cuts", default="", help="folder with shot_01.png ... (default animation/manual/<id>)")
    ap.add_argument("--out", default="")
    ap.add_argument("--shots", default="", help="e.g. 1,2 for a quick test")
    ap.add_argument("--lead", type=float, default=1.0, help="seconds of channel card before the voice starts")
    ap.add_argument("--channel", default=CHANNEL)
    ap.add_argument("--no-subtitles", action="store_true")
    ap.add_argument("--no-logo", action="store_true", help="leave out the channel logo (top right)")
    ap.add_argument("--edits", default="", help="edits saved by the editing page (animation/editor), as JSON")
    args = ap.parse_args()

    data = json.load(open(os.path.join(HERE, "stories", f"{args.story}.json"), encoding="utf-8"))
    cuts = args.cuts or os.path.join(HERE, "manual", args.story)
    out = args.out or os.path.join(HERE, "out", args.story, f"{args.story}.mp4")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    wanted = {int(s) for s in args.shots.split(",") if s.strip()}
    shots = [s for s in data["shots"] if not wanted or s["shot"] in wanted]
    plan = load_plan(cuts, data)
    edits = json.load(open(args.edits, encoding="utf-8")) if args.edits else {}
    for shot, pics in edits.get("pictures", {}).items():
        plan["shots"][int(shot)] = [{"image": p["image"] + ".png", "from_unit": p.get("from")} if k else p["image"] + ".png"
                                    for k, p in enumerate(pics)]
    for s in data["shots"]:
        s["motion"] = edits.get("motions", {}).get(str(s["shot"]), s["motion"])
    names = lambda s: [g["image"] if isinstance(g, dict) else g for g in plan["shots"][s["shot"]]]
    missing = sorted({p for s in shots for p in names(s)} | set(plan["opening"].values()))
    missing = [p for p in missing if not os.path.exists(os.path.join(cuts, p))]
    if missing:
        raise SystemExit(f"missing pictures {missing} in {cuts}")
    gaps = pauses(args.audio)

    # Pieces of the video: [picture, motion, from, to, text card, card height] on the narration clock.
    pieces = []
    for s in shots:
        given = plan["shots"][s["shot"]]
        pics = [g["image"] if isinstance(g, dict) else g for g in given]
        # Several pictures for one shot: a picture given as {"image": ..., "from": "words"} starts where
        # those words are spoken; otherwise change at the sentence ends nearest to equal parts.
        marks = [s["start"]]
        units = subtitles(s["lines"], gaps)
        for k in range(1, len(pics)):
            unit = given[k].get("from_unit") if isinstance(given[k], dict) else None
            if unit:  # from the editing page: start with that subtitle line
                i = int(unit.rsplit("-", 1)[1])
                marks.append(units[i][0] if i < len(units) else s["start"])
                continue
            words = given[k].get("from") if isinstance(given[k], dict) else None
            if words:
                line = next((l for l in s["lines"] if words in l["text"]), None)
                if line is None:
                    raise SystemExit(f"shot {s['shot']}: no line says {words!r}")
                i = line["text"].index(words)
                marks.append(line["start"] if i == 0 else time_at(line, i, gaps))
                continue
            goal = s["start"] + (s["end"] - s["start"]) * k / len(pics)
            ends = [u[1] for u in units if marks[-1] + 2 < u[1] < s["end"] - 2] or [goal]
            marks.append(min(ends, key=lambda e: abs(e - goal)))
        marks.append(s["end"])
        for k, picture in enumerate(pics):
            if pieces and pieces[-1][0] == picture and abs(pieces[-1][3] - marks[k]) < 1.5:
                pieces[-1][3] = marks[k + 1]  # same picture as before: keep the camera going, no fade
            else:
                pieces.append([picture, s["motion"], marks[k], marks[k + 1], None, 0.5])
    lead, title_end = 0.0, 0.0
    first = data["shots"][0]
    if shots[0] is first:
        line = first["lines"][0]
        title = data.get("title", "")
        c_at, t_at = line["text"].find(args.channel), line["text"].find(title) if title else -1
        if c_at >= 0 and t_at > c_at:
            lead = args.lead
            channel_end = time_at(line, c_at + len(args.channel) + 1, gaps)
            title_end = time_at(line, t_at + len(title) + 1, gaps)
            pieces[0][2] = title_end
            pieces[:0] = [
                [plan["opening"]["channel"], "slow zoom in", -lead, channel_end,
                 text_card([(args.channel, 150, (255, 196, 64))], TITLE_FONT), 0.2],
                [plan["opening"]["title"], "gentle zoom in", channel_end, title_end,
                 text_card([("오늘의 이야기", 70, (255, 250, 235)), (title, 132, (255, 250, 235))], TITLE_FONT), 0.8],
            ]
            print(f"opening: channel card until {channel_end:.2f}s, title card until {title_end:.2f}s (voice clock)")
    for p in pieces:
        p[0] = os.path.join(cuts, p[0])

    tmp = tempfile.mkdtemp()
    clips = []
    for n, (src, motion, a, b, card, card_y) in enumerate(pieces):
        # Each clip runs FADE longer (except the last) so the cross-fade eats into the next piece, not this one.
        seconds = b - a + (FADE if n < len(pieces) - 1 else 0)
        clip = os.path.join(tmp, f"{n:02d}.mp4")
        print(f"{os.path.basename(src)}: {seconds:.1f}s, {motion}", flush=True)
        render_shot(src, motion, seconds, clip, card, card_y)
        clips.append((clip, seconds))

    start = shots[0]["start"]
    length = shots[-1]["end"] - start
    chain, last, at = [], "0:v", 0.0
    inputs = []
    for i, (clip, seconds) in enumerate(clips):
        inputs += ["-i", clip]
        if i:
            at += clips[i - 1][1] - FADE
            chain.append(f"[{last}][{i}:v]xfade=transition=fade:duration={FADE}:offset={at:.3f}[v{i}]")
            last = f"v{i}"
    if not args.no_subtitles:
        ass = os.path.join(tmp, "subs.ass")
        subs = []
        for s in shots:  # per shot, so each line has the id the editing page uses (s<shot>-<n>)
            for i, (a, b, text, narr) in enumerate(subtitles(s["lines"], gaps)):
                text = edits.get("subs", {}).get(f"s{s['shot']}-{i}", text).strip()
                if b > title_end and text:
                    subs.append((max(a, title_end), b, text, narr))
        # Times are on the voice clock; in the video the voice starts after the lead and the cut starts at `start`.
        ass_file(subs, lead - start, ass, edits.get("style"))
        chain.append(f"[{last}]subtitles={ass}:fontsdir={FONT_DIR}[vs]")
        last = "vs"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", *inputs, "-ss", f"{start}", "-t", f"{length}", "-i", args.audio]
    if not args.no_logo and os.path.exists(LOGO):
        # Channel logo fixed in the top-right corner for the whole video.
        cmd += ["-i", logo_with_halo(LOGO, os.path.join(tmp, "logo.png"))]
        chain.append(f"[{len(clips) + 1}:v]scale={LOGO_WIDTH}:-1,format=rgba[logo];"
                     f"[{last}][logo]overlay=W-w-{LOGO_MARGIN}:{LOGO_MARGIN}[vl]")
        last = "vl"
    audio = f"[{len(clips)}:a]adelay={int(lead * 1000)}:all=1,apad[a]"
    cmd += ["-filter_complex", ";".join(chain + [audio]), "-map", f"[{last}]" if chain else "0:v", "-map", "[a]",
            "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-t", f"{lead + length:.3f}", "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)
    print(f"wrote {out}")


if __name__ == "__main__":
    sys.exit(main())
