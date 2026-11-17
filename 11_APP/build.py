#!/usr/bin/env python3
"""Build the Port Meridian Keeper web app.

Packs the repository's rules, Keeper doctrine, live campaign state and
reference library into one self-contained HTML page:

    python 11_APP/build.py            -> 11_APP/dist/port_meridian_keeper.html

Re-run it whenever repository sources change (for example after a new
CURRENT_CAMPAIGN_STATE.md save), then republish the page.

Out-of-game tooling only: it reads sources and never edits campaign files.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / "11_APP"
TEMPLATE = APP / "keeper_app.html"
OUT = APP / "dist" / "port_meridian_keeper.html"

# Sent to the Keeper with every request (kept small on purpose).
CORE = [
    "AGENTS.md",
    "RULEBOOK.md",
    "08_KEEPER/01_LIVING_STORY_AND_ONE_FILE_PROTOCOL.md",
    "01_RULES/04_COMBAT_QUICK_CARD.md",
    "08_KEEPER/05_OUTPUT_FORMAT.md",
    "09_STATE/LOGAN_BROWN_CHARACTER.md",
]
STATE = "09_STATE/CURRENT_CAMPAIGN_STATE.md"

# Everything the Keeper may look up on demand.
LIBRARY_DIRS = [
    "01_RULES", "02_WORLD", "03_PLAYER", "04_EQUIPMENT",
    "05_CHARACTERS", "06_FACTIONS", "07_CASES", "08_KEEPER",
]
LIBRARY_EXTRA = ["09_STATE/LOGAN_BROWN_CHARACTER.md", "README.md"]
# Session history: looked up only when the player refers to something earlier.
HISTORY_DIR = "09_STATE/ARCHIVE"
CHUNK = 24_000  # characters per lookup part (tool results are capped at 32 KB)


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def library() -> dict[str, list[str]]:
    paths: list[str] = []
    for d in LIBRARY_DIRS:
        for p in sorted((ROOT / d).rglob("*")):
            if p.is_file() and p.suffix in {".md", ".json"}:
                paths.append(p.relative_to(ROOT).as_posix())
    paths += [p for p in LIBRARY_EXTRA if (ROOT / p).exists()]
    paths += sorted(p.relative_to(ROOT).as_posix() for p in (ROOT / HISTORY_DIR).glob("*") if p.is_file())
    lib: dict[str, list[str]] = {}
    for rel in paths:
        text = read(rel)
        parts, start = [], 0
        while start < len(text):
            end = min(len(text), start + CHUNK)
            if end < len(text):  # break on a line boundary
                nl = text.rfind("\n", start + CHUNK // 2, end)
                end = nl + 1 if nl > 0 else end
            parts.append(text[start:end])
            start = end
        lib[rel] = parts or [""]
    return lib


def main() -> None:
    lib = library()
    # chapter number -> file, read from each chapter's "# 1.2 Title" heading
    chapters = {}
    for rel, parts in lib.items():
        m = re.match(r"# (\d+\.\d+) ", parts[0])
        if m:
            chapters[m.group(1)] = rel
    chapters["9.2"] = "09_STATE/LOGAN_BROWN_CHARACTER.md"
    bundle = {
        "core": {rel: read(rel) for rel in CORE},
        "state": read(STATE),
        "library": lib,
        "chapters": chapters,
    }
    payload = json.dumps(bundle, ensure_ascii=False).replace("</", "<\\/")
    html = TEMPLATE.read_text(encoding="utf-8")
    marker = "/*__BUNDLE__*/null"
    if marker not in html:
        raise SystemExit("bundle marker missing from template")
    html = html.replace(marker, payload)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(html, encoding="utf-8")
    n = len(bundle["library"])
    print(f"wrote {OUT.relative_to(ROOT)} ({OUT.stat().st_size // 1024} KB, {n} reference files)")


if __name__ == "__main__":
    main()
