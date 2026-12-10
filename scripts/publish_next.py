#!/usr/bin/env python3
"""Auto-publish the next queued daily learning entry and update README.md."""

from __future__ import annotations

import argparse
import datetime
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QUEUE_DIR = ROOT / "queue"
DAYS_DIR = ROOT / "days"
README_PATH = ROOT / "README.md"

START_MARKER = "<!-- DAILY_LOG_START -->"
END_MARKER = "<!-- DAILY_LOG_END -->"
WIB = datetime.timezone(datetime.timedelta(hours=7))


def natural_day_key(path: Path) -> tuple[int, str]:
    match = re.search(r"day-(\d+)", path.name, re.IGNORECASE)
    return (int(match.group(1)) if match else 999999, path.name.lower())


def load_entry_meta(day_dir: Path) -> dict[str, str]:
    meta_file = day_dir / "meta.json"
    data: dict[str, str] = {}
    if meta_file.exists():
        try:
            data = json.loads(meta_file.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            data = {}

    day_match = re.search(r"day-(\d+)", day_dir.name, re.IGNORECASE)
    default_day = f"Day {int(day_match.group(1)):02d}" if day_match else day_dir.name
    default_title = re.sub(r"^day-\d+-?", "", day_dir.name, flags=re.IGNORECASE).replace("-", " ").title() or day_dir.name

    return {
        "day": str(data.get("day") or default_day),
        "date": str(data.get("date") or "-"),
        "title": str(data.get("title") or default_title),
        "course": str(data.get("course") or "Psychology"),
        "type": str(data.get("type") or "Learning Note"),
        "folder": day_dir.name,
    }


def rebuild_readme() -> None:
    DAYS_DIR.mkdir(exist_ok=True)
    day_dirs = sorted(
        [p for p in DAYS_DIR.iterdir() if p.is_dir() and not p.name.startswith(".")],
        key=natural_day_key,
    )

    lines = [
        "| Day | Date (WIB) | Topic | Course / Domain | Type |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]

    if not day_dirs:
        lines.append("| - | - | *Belum ada entri yang dipublish.* | - | - |")
    else:
        for day_dir in day_dirs:
            meta = load_entry_meta(day_dir)
            link = f"[{meta['title']}](./days/{meta['folder']}/README.md)"
            lines.append(
                f"| **{meta['day']}** | {meta['date']} | {link} | {meta['course']} | `{meta['type']}` |"
            )

    table_md = "\n".join(lines)
    content = README_PATH.read_text(encoding="utf-8")
    pattern = re.compile(
        rf"{re.escape(START_MARKER)}.*?{re.escape(END_MARKER)}",
        re.DOTALL,
    )
    replacement = f"{START_MARKER}\n{table_md}\n{END_MARKER}"

    if not pattern.search(content):
        raise RuntimeError(f"Markers {START_MARKER} / {END_MARKER} not found in README.md")

    updated = pattern.sub(replacement, content, count=1)
    README_PATH.write_text(updated, encoding="utf-8")


def publish_next() -> str | None:
    QUEUE_DIR.mkdir(exist_ok=True)
    DAYS_DIR.mkdir(exist_ok=True)

    candidates = sorted(
        [p for p in QUEUE_DIR.iterdir() if p.is_dir() and not p.name.startswith(".")],
        key=natural_day_key,
    )
    if not candidates:
        return None

    target = candidates[0]
    destination = DAYS_DIR / target.name
    if destination.exists():
        raise RuntimeError(f"Destination already exists: {destination}")

    shutil.move(str(target), str(destination))

    meta_file = destination / "meta.json"
    today_wib = datetime.datetime.now(WIB).strftime("%Y-%m-%d")
    if meta_file.exists():
        try:
            meta = json.loads(meta_file.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            meta = {}
    else:
        meta = {}

    if not meta.get("date") or meta.get("date") == "TBD":
        meta["date"] = today_wib
        meta_file.write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    rebuild_readme()
    return target.name


def main() -> int:
    parser = argparse.ArgumentParser(description="Publish next queued daily note to days/ and update README.md.")
    parser.add_argument("--rebuild-only", action="store_true", help="Only rebuild the README table from days/.")
    args = parser.parse_args()

    if args.rebuild_only:
        rebuild_readme()
        print("REBUILT_README")
        return 0

    published = publish_next()
    if published is None:
        print("NO_QUEUE_ITEMS")
        return 0

    print(f"PUBLISHED={published}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
