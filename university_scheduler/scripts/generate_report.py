"""
Report generator for the university scheduler project.

Creates PROJECT_REPORT.md with a short overview followed by the full
source listings for all text-based project files. Binary assets (db, pdf,
images, caches) are skipped automatically.
"""

from __future__ import annotations

import pathlib
import textwrap
from typing import Iterable


ROOT = pathlib.Path(__file__).resolve().parent.parent
OUTPUT_FILE = ROOT / "PROJECT_REPORT.md"

# Directories/files to ignore entirely
SKIP_DIR_NAMES = {
    ".git",
    ".venv",
    "__pycache__",
    "instance",
    "terminals",
    ".cursor",
    "database",
    "images",
}
SKIP_FILE_NAMES = {
    "app.log",
    "section_4_timetable.pdf",
    "uni_sched.db",
    "university.db",
}

# Extensions we keep; other extensions are probed and included if they
# decode as UTF-8 text.
PREFERRED_EXTENSIONS = {
    ".py",
    ".html",
    ".css",
    ".js",
    ".md",
    ".txt",
    ".sql",
    ".ini",
    ".mako",
    ".csv",
    ".json",
}

SUMMARY = textwrap.dedent(
    """
    # University Scheduler - Full Source Report

    This file is auto-generated and contains:
    1) A concise project overview
    2) Full listings of text-based source files in the repository

    ## Project Overview
    - Stack: Flask (Python), SQLAlchemy, Flask-Migrate, Flask-Login
    - Purpose: Manage university setup (departments, programs, rooms, teachers),
      generate timetables via AI helpers, and provide admin/viewer dashboards,
      analytics, and exports.
    - Notable modules:
      - `ai_engine/` - CSP, GA, conflict detection, and optimizer scaffolding
      - `routes/` - Auth, admin setup, scheduling, export, and reports
      - `services/` - Import and timetable helpers
      - `models/` - SQLAlchemy models for university domain
      - `templates/` and `static/` - UI layer
    - How to generate: `python scripts/generate_report.py`
    """
).strip() + "\n"


def should_skip(path: pathlib.Path) -> bool:
    """Return True when a path should not be included."""
    if path.name in SKIP_FILE_NAMES:
        return True
    for part in path.parts:
        if part in SKIP_DIR_NAMES:
            return True
    return False


def is_text_file(path: pathlib.Path) -> bool:
    """Heuristic check to ensure the file decodes as UTF-8 text."""
    try:
        path.read_bytes().decode("utf-8")
        return True
    except UnicodeDecodeError:
        return False


def iter_source_files(root: pathlib.Path) -> Iterable[pathlib.Path]:
    for path in sorted(root.rglob("*")):
        if path.is_dir() or should_skip(path):
            continue
        ext = path.suffix.lower()
        if ext in PREFERRED_EXTENSIONS or is_text_file(path):
            yield path


def build_report() -> None:
    OUTPUT_FILE.write_text(SUMMARY, encoding="utf-8")
    with OUTPUT_FILE.open("a", encoding="utf-8") as fh:
        for path in iter_source_files(ROOT):
            rel = path.relative_to(ROOT)
            language = path.suffix.lstrip(".") or ""
            fh.write(f"\n\n## {rel}\n\n```{language}\n")
            fh.write(path.read_text(encoding="utf-8", errors="replace"))
            fh.write("\n```\n")
    print(f"Wrote report to {OUTPUT_FILE}")


if __name__ == "__main__":
    build_report()

