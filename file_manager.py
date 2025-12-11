"""File management for animation JSON persistence.

Handles saving timestamped animation files and loading historical data from disk.
"""

from __future__ import annotations

import glob
import json
import os
import time

from config import ANIMATION_FOLDER, LATEST_FILE_NAME


def ensure_folders_exist() -> str:
    """Ensure output directory exists.

    Returns:
        Absolute path to the animation folder.
    """
    if not os.path.exists(ANIMATION_FOLDER):
        os.makedirs(ANIMATION_FOLDER)
    return ANIMATION_FOLDER

def save_animation(data: dict, prompt: str) -> tuple[str, str]:
    """Save animation data with timestamped filename and update latest.json.

    Args:
        data: Animation keyframe dictionary.
        prompt: User's original motion prompt.

    Returns:
        Tuple of (timestamped_file_path, latest_file_path).
    """
    folder = ensure_folders_exist()

    timestamp = int(time.time())
    safe_name = prompt.lower().strip().replace(" ", "_")[:25]
    filename = f"{safe_name}_{timestamp}.json"
    file_path = os.path.join(folder, filename)

    data["_meta_prompt"] = prompt
    data["_meta_timestamp"] = time.strftime("%H:%M:%S")

    with open(file_path, "w") as f:
        json.dump(data, f, indent=4)

    latest_path = os.path.join(folder, LATEST_FILE_NAME)
    with open(latest_path, "w") as f:
        json.dump(data, f, indent=4)

    return file_path, latest_path

def load_history_from_disk() -> list[dict]:
    """Load all saved animations from disk (excluding latest.json).

    Returns:
        List of animation records, sorted newest first. Each record contains:
        prompt, file_path, data, and timestamp.
    """
    ensure_folders_exist()
    history = []

    pattern = os.path.join(ANIMATION_FOLDER, "*.json")
    files = glob.glob(pattern)
    files.sort(key=os.path.getmtime, reverse=True)

    for fpath in files:
        if "latest.json" in fpath:
            continue

        try:
            with open(fpath, "r") as f:
                data = json.load(f)

            prompt = data.get("_meta_prompt", os.path.basename(fpath))
            timestamp = data.get("_meta_timestamp", "")

            history.append({
                "prompt": prompt,
                "file_path": fpath,
                "data": data,
                "timestamp": timestamp,
            })
        except Exception:
            continue

    return history