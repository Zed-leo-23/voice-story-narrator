"""Turn finished still cuts + the narration into a video (no GPU, just ffmpeg).

    python3 animation/make_video.py tiger-persimmon --audio full_story.wav
    python3 animation/make_video.py tiger-persimmon --audio full_story.wav --cuts animation/manual/tiger-persimmon

Each shot is shown from its start to its end time (stories/<id>.json) with a slow
camera move picked from its "motion" note (zoom in/out, pan, shake), and shots
cross-fade into each other. Writes animation/out/<id>/<id>.mp4 (1920x1080, 30 fps).

The Gemini app puts a small sparkle mark near the bottom-right corner of free
pictures, so every cut is first cropped to its top-left 88% (same 16:9 shape).
"""
import argparse, json, math, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1920, 1080, 30
FADE = 0.6  # seconds of cross-fade between shots
KEEP = 0.88  # share of width/height kept from the top-left (drops the corner mark)


def camera(motion: str, t: float):
    """t goes 0 -> 1 over the shot. Returns (zoom, cx, cy): zoom >= 1, centre of the view in 0..1."""
    m = motion.lower()
    ease = 0.5 - 0.5 * math.cos(math.pi * t)
    zoom, cx, cy = 1.06, 0.5, 0.5
    if "zoom out" in m:
        zoom = 1.18 - 0.12 * ease
    elif "zoom in" in m or "push in" in m:
        zoom = 1.04 + (0.16 if "push" in m else 0.12) * ease
    if "pan" in m:
        zoom = max(zoom, 1.15)
        span = 0.5 - 0.5 / zoom  # how far the centre can move each way
        if "down" in m:
            cy = 0.5 + span * (2 * ease - 1)
        elif "right" in m or "left to right" in m:
            cx = 0.5 + span * (2 * (ease if "fast" not in m else t) - 1)
        else:
            cx = 0.5 - span * (2 * ease - 1)
    if "shake" in m:
        zoom = max(zoom, 1.1)
        cx += 0.006 * math.sin(t * 90)
        cy += 0.005 * math.sin(t * 130 + 1)
    return zoom, cx, cy


def render_shot(src: str, motion: str, seconds: float, out: str) -> None:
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
        ff.stdin.write(frame.tobytes())
    ff.stdin.close()
    if ff.wait():
        raise SystemExit(f"ffmpeg failed on {src}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("story")
    ap.add_argument("--audio", required=True, help="the narration (full_story.wav)")
    ap.add_argument("--cuts", default="", help="folder with shot_01.png ... (default animation/manual/<id>)")
    ap.add_argument("--out", default="")
    ap.add_argument("--shots", default="", help="e.g. 1,2 for a quick test (video only, audio trimmed)")
    args = ap.parse_args()

    data = json.load(open(os.path.join(HERE, "stories", f"{args.story}.json"), encoding="utf-8"))
    cuts = args.cuts or os.path.join(HERE, "manual", args.story)
    out = args.out or os.path.join(HERE, "out", args.story, f"{args.story}.mp4")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    wanted = {int(s) for s in args.shots.split(",") if s.strip()}
    shots = [s for s in data["shots"] if not wanted or s["shot"] in wanted]
    missing = [s["shot"] for s in shots if not os.path.exists(os.path.join(cuts, f"shot_{s['shot']:02d}.png"))]
    if missing:
        raise SystemExit(f"missing cuts {missing} in {cuts}")

    tmp = tempfile.mkdtemp()
    clips = []
    for n, s in enumerate(shots):
        # Each clip runs FADE longer (except the last) so the cross-fade eats into the next shot, not this one.
        seconds = s["end"] - s["start"] + (FADE if n < len(shots) - 1 else 0)
        clip = os.path.join(tmp, f"{s['shot']:02d}.mp4")
        print(f"shot {s['shot']}: {seconds:.1f}s, {s['motion']}", flush=True)
        render_shot(os.path.join(cuts, f"shot_{s['shot']:02d}.png"), s["motion"], seconds, clip)
        clips.append((clip, seconds))

    # Chain the clips with xfade, then lay the narration under them.
    inputs, chain, last, at = [], [], "0:v", 0.0
    for i, (clip, seconds) in enumerate(clips):
        inputs += ["-i", clip]
        if i:
            at += clips[i - 1][1] - FADE
            chain.append(f"[{last}][{i}:v]xfade=transition=fade:duration={FADE}:offset={at:.3f}[v{i}]")
            last = f"v{i}"
    start = shots[0]["start"]
    length = shots[-1]["end"] - start
    cmd = ["ffmpeg", "-y", "-loglevel", "error", *inputs, "-ss", f"{start}", "-t", f"{length}", "-i", args.audio]
    if chain:
        cmd += ["-filter_complex", ";".join(chain), "-map", f"[{last}]"]
    else:
        cmd += ["-map", "0:v"]
    cmd += ["-map", f"{len(clips)}:a", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)
    print(f"wrote {out}")


if __name__ == "__main__":
    sys.exit(main())
