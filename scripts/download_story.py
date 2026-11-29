"""Download a recorded story into recordings/<id>/ under its friendly name.

    python3 scripts/download_story.py fake-fortune smell-price ...

Saves 엉뚱한동화극장_<편 이름>편.wav (the release's full_story.wav) and timeline.json.
"""

import os
import sys
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from episode_name import REPO_ROOT, episode_filename  # noqa: E402

RELEASE = "https://github.com/Zed-leo-23/voice-story-narrator/releases/download/story-{id}/{name}"


def download(story_id: str) -> str:
    out = os.path.join(REPO_ROOT, "recordings", story_id)
    os.makedirs(out, exist_ok=True)
    wav = os.path.join(out, episode_filename(story_id))
    urllib.request.urlretrieve(RELEASE.format(id=story_id, name="full_story.wav"), wav)
    urllib.request.urlretrieve(RELEASE.format(id=story_id, name="timeline.json"), os.path.join(out, "timeline.json"))
    return wav


if __name__ == "__main__":
    for sid in sys.argv[1:]:
        print(download(sid))
