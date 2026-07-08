#!/usr/bin/env python3
"""Save a NexVision DSU without overwriting existing files."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


def slug_name(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.strip().lower()).strip("-")
    return slug or "user"


def load_json(path: Path, fallback: dict) -> dict:
    try:
        with path.open("r", encoding="utf-8") as handle:
            data = json.load(handle)
        return data if isinstance(data, dict) else fallback.copy()
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return fallback.copy()


def write_json(path: Path, data: dict) -> None:
    path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def next_available_path(day_dir: Path, stem: str) -> tuple[Path, bool]:
    candidate = day_dir / f"{stem}.txt"
    if not candidate.exists():
        return candidate, False

    version = 2
    while True:
        candidate = day_dir / f"{stem}-v{version}.txt"
        if not candidate.exists():
            return candidate, True
        version += 1


def split_values(values: list[str]) -> list[str]:
    items: list[str] = []
    for value in values:
        for part in re.split(r"\r?\n|;", value):
            cleaned = part.strip()
            if cleaned:
                items.append(cleaned)
    return items


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Save a NexVision DSU.")
    parser.add_argument("--root", required=True, help="DSU root folder")
    parser.add_argument("--name", required=True, help="Sender name")
    parser.add_argument("--date", required=True, help="DSU date as YYYY-MM-DD")
    parser.add_argument("--display-date", required=True, help="Display date")
    parser.add_argument("--last-working-day", required=True)
    parser.add_argument("--completed", action="append", default=[])
    parser.add_argument("--planned", action="append", default=[])
    parser.add_argument("--blockers", required=True)
    parser.add_argument("--dsu-text", required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    root = Path(args.root).expanduser().resolve()
    day_dir = root / args.date
    day_dir.mkdir(parents=True, exist_ok=True)

    stem = slug_name(args.name)
    saved_path, versioned = next_available_path(day_dir, stem)
    saved_path.write_text(args.dsu_text.rstrip() + "\n", encoding="utf-8")

    profile_path = root / ".nexvision-dsu-profile.json"
    profile = load_json(profile_path, {})
    profile.update(
        {
            "name": args.name,
            "preferred_format": "nexvision-dsu",
            "folder_structure": "daily",
            "file_pattern": "name.txt",
        }
    )
    write_json(profile_path, profile)

    index_path = root / ".nexvision-dsu-index.json"
    index = load_json(index_path, {"entries": []})
    entries = index.get("entries")
    if not isinstance(entries, list):
        entries = []
    entries.append(
        {
            "date": args.date,
            "display_date": args.display_date,
            "name": args.name,
            "path": saved_path.relative_to(root).as_posix(),
            "last_working_day": args.last_working_day,
            "completed": split_values(args.completed),
            "planned_today": split_values(args.planned),
            "blockers": args.blockers,
        }
    )
    index["entries"] = entries
    write_json(index_path, index)

    print(
        json.dumps(
            {
                "saved_path": str(saved_path),
                "profile_path": str(profile_path),
                "index_path": str(index_path),
                "versioned": versioned,
            },
            ensure_ascii=False,
        )
    )


if __name__ == "__main__":
    main()
