"""Build the files for the phone editing page (animation/editor/index.html).

    python3 animation/editor/build_data.py tiger-persimmon --audio full_story.wav --out <folder>

Writes into <folder>: data.json (shots, subtitle lines with times, which picture where),
img/*.jpg (smaller copies of the cuts), story.mp3 (the narration), logo.png.
Publish <folder> together with index.html as one artifact.
"""
import argparse, json, os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from make_video import CHANNEL, KEEP, LOGO, load_plan, pauses, subtitles, time_at  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("story")
    ap.add_argument("--audio", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    anim = os.path.dirname(HERE)
    data = json.load(open(os.path.join(anim, "stories", f"{args.story}.json"), encoding="utf-8"))
    cuts = os.path.join(anim, "manual", args.story)
    plan = load_plan(cuts, data)
    gaps = pauses(args.audio)
    os.makedirs(os.path.join(args.out, "img"), exist_ok=True)

    from PIL import Image
    images = sorted(f for f in os.listdir(cuts) if f.startswith("shot_") and f.endswith(".png"))
    for f in images:
        im = Image.open(os.path.join(cuts, f)).convert("RGB")
        w, h = im.size
        im = im.crop((0, 0, round(w * KEEP), round(h * KEEP))).resize((1280, 720), Image.LANCZOS)
        im.save(os.path.join(args.out, "img", f[:-4] + ".jpg"), quality=82)
    shutil.copy(LOGO, os.path.join(args.out, "logo.png"))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", args.audio, "-ac", "1", "-b:a", "64k",
                    os.path.join(args.out, "story.mp3")], check=True)

    line0 = data["shots"][0]["lines"][0]
    title = data.get("title", "")
    c_at, t_at = line0["text"].find(CHANNEL), line0["text"].find(title)
    channel_end = time_at(line0, c_at + len(CHANNEL) + 1, gaps) if c_at >= 0 else 0
    title_end = time_at(line0, t_at + len(title) + 1, gaps) if t_at > c_at >= 0 else 0

    shots = []
    for s in data["shots"]:
        units = [{"id": f"s{s['shot']}-{i}", "start": round(a, 2), "end": round(b, 2), "text": t, "narr": n}
                 for i, (a, b, t, n) in enumerate(subtitles(s["lines"], gaps))]
        pics = []
        for g in plan["shots"][s["shot"]]:
            image, words = (g["image"], g.get("from")) if isinstance(g, dict) else (g, None)
            frm = next((u["id"] for u in units if words and words in u["text"]), None)
            pics.append({"image": image[:-4], "from": frm})
        shots.append({"shot": s["shot"], "start": s["start"], "end": s["end"], "motion": s["motion"],
                      "picture": s["picture"], "units": units, "pictures": pics})
    out = {"story": args.story, "title": title, "channel": CHANNEL, "duration": data["duration"],
           "opening": {"channel_end": round(channel_end, 2), "title_end": round(title_end, 2),
                       "channel_image": plan["opening"]["channel"][:-4], "title_image": plan["opening"]["title"][:-4]},
           "images": [f[:-4] for f in images], "shots": shots}
    json.dump(out, open(os.path.join(args.out, "data.json"), "w", encoding="utf-8"), ensure_ascii=False)
    print(f"{len(images)} pictures, {sum(len(s['units']) for s in shots)} subtitle lines -> {args.out}")


if __name__ == "__main__":
    main()
