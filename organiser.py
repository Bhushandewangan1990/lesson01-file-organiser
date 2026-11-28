"""Lesson 1 - File Organiser: moves files from an 'inbox' folder into sub-folders by type.

Usage:  python organiser.py <inbox_folder> [--dry-run]
Output: one JSON line on stdout (so a workflow tool such as Node-RED can read it).
Logs:   organiser.log (next to this script)
"""
import argparse
import json
import logging
import shutil
import sys
from pathlib import Path

CATEGORIES = {
    "documents": {".pdf", ".docx", ".doc", ".txt", ".pptx"},
    "spreadsheets": {".xlsx", ".xls", ".csv"},
    "images": {".png", ".jpg", ".jpeg", ".gif"},
}
FALLBACK = "others"

logging.basicConfig(
    filename=Path(__file__).with_name("organiser.log"),
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)


def category_for(path: Path) -> str:
    ext = path.suffix.lower()
    for name, extensions in CATEGORIES.items():
        if ext in extensions:
            return name
    return FALLBACK


def organise(inbox: Path, dry_run: bool = False) -> dict:
    if not inbox.is_dir():
        raise NotADirectoryError(f"Inbox folder not found: {inbox}")
    moved, errors = [], []
    for item in sorted(inbox.iterdir()):
        if not item.is_file():
            continue  # skip sub-folders
        target_dir = inbox / category_for(item)
        target = target_dir / item.name
        try:
            if target.exists():  # never overwrite
                target = target_dir / f"{item.stem}_dup{item.suffix}"
            if not dry_run:
                target_dir.mkdir(exist_ok=True)
                shutil.move(str(item), str(target))
            moved.append({"file": item.name, "to": target_dir.name})
            logging.info("%s %s -> %s", "WOULD MOVE" if dry_run else "MOVED", item.name, target_dir.name)
        except OSError as exc:
            errors.append({"file": item.name, "error": str(exc)})
            logging.error("Failed on %s: %s", item.name, exc)
    return {"dry_run": dry_run, "moved": moved, "errors": errors, "count": len(moved)}


def main() -> int:
    parser = argparse.ArgumentParser(description="Organise files by type.")
    parser.add_argument("inbox", type=Path)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    try:
        result = organise(args.inbox, args.dry_run)
    except Exception as exc:  # report failures as JSON too
        logging.exception("Run failed")
        print(json.dumps({"error": str(exc)}))
        return 1
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())