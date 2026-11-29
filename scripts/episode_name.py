"""Friendly file name for a story recording: 엉뚱한동화극장_<편 이름>편.wav

The 편 이름 comes from automation_state/episode_names.json (keyed by the script
file name without .txt), else from the script's "주제:" line.
"""

import json
import os
import re

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAMES = os.path.join(REPO_ROOT, "automation_state", "episode_names.json")
SCRIPTS = os.path.join(REPO_ROOT, "automation_state", "scripts")


def episode_title(story_id: str) -> str:
    try:
        with open(NAMES, encoding="utf-8") as f:
            name = json.load(f).get(story_id)
        if name:
            return name
    except (OSError, ValueError):
        pass
    try:
        with open(os.path.join(SCRIPTS, f"{story_id}.txt"), encoding="utf-8") as f:
            for line in f:
                key, sep, value = line.partition(":")
                if sep and key.strip() == "주제" and value.strip():
                    return value.strip()
    except OSError:
        pass
    return story_id


def episode_filename(story_id: str, ext: str = ".wav") -> str:
    name = re.sub(r'[\\/:*?"<>|]', " ", episode_title(story_id)).strip()
    return f"엉뚱한동화극장_{name}편{ext}"
