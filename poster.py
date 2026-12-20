"""Preview one queued JPEG. Live publishing requires explicit opt-in."""

import argparse
import json
import os
import random
from pathlib import Path

ROOT = Path(__file__).parent


def select_photo(folder, name=None):
    options = [
        p
        for p in folder.iterdir()
        if not p.is_symlink() and p.is_file() and p.suffix.lower() in {".jpg", ".jpeg"}
    ]
    if name is not None:
        options = [p for p in options if p.name == name]
    if not options:
        raise ValueError("No matching JPEG found in photos/.")
    return random.choice(options)


def publish(photo, caption, client):
    if not client.login():
        raise RuntimeError("Login failed. No upload attempted.")
    if not client.uploadPhoto(str(photo), caption):
        raise RuntimeError("Upload failed. The source photo is unchanged.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--publish", action="store_true", help="Attempt one live upload"
    )
    parser.add_argument("--photo", help="Name of a JPEG in photos/")
    args = parser.parse_args()
    try:
        photo = select_photo(ROOT / "photos", args.photo)
        config = ROOT / "config.json"
        caption = (
            json.loads(config.read_text(encoding="utf-8")).get("caption", "")
            if config.exists()
            else ""
        )
        if not isinstance(caption, str):
            raise ValueError("Caption must be text.")
    except (ValueError, OSError, AttributeError):
        parser.error(
            "Check photos/ for a matching JPEG and confirm config.json is valid."
        )
    if not args.publish:
        print(f"Preview only · {photo.name} · {len(caption)} caption characters")
        return
    username = os.getenv("IG_USERNAME")
    password = os.getenv("IG_PASSWORD")
    if not username or not password:
        parser.error("Missing account settings. See README.md.")
    try:
        from InstagramAPI import InstagramAPI

        publish(photo, caption, InstagramAPI(username, password))
    except Exception:
        parser.error("Could not confirm the upload. Check the account before retrying.")
    print("Upload confirmed.")


if __name__ == "__main__":
    main()
