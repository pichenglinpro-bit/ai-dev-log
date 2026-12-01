#!/usr/bin/env python3
"""Update the Daily Index table in README.md from daily/YYYY/YYYY-MM-DD.md files."""

from __future__ import annotations

import re
import sys
from pathlib import Path

START_MARKER = "<!-- INDEX_START -->"
END_MARKER = "<!-- INDEX_END -->"


def parse_entry(path: Path) -> tuple[str, str, str]:
    date_str = path.stem
    text = path.read_text(encoding="utf-8", errors="replace")
    summary = ""
    tags = ""
    for line in text.splitlines():
        m_sum = re.match(r"^>\s*\*\*Summary\*\*:\s*(.+)$", line.strip())
        if m_sum and not summary:
            summary = m_sum.group(1).strip()
        m_tag = re.match(r"^>\s*\*\*Tags\*\*:\s*(.+)$", line.strip())
        if m_tag and not tags:
            tags = m_tag.group(1).strip()
    if not summary:
        for line in text.splitlines():
            s = line.strip()
            if s.startswith("- "):
                summary = s[2:].strip()[:80]
                break
    return date_str, summary or "Daily TIL notes", tags or "-"


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    daily_dir = repo_root / "daily"
    readme_path = repo_root / "README.md"

    entries = sorted(daily_dir.glob("*/*.md"), reverse=True) if daily_dir.exists() else []

    if not entries:
        table = "_No entries yet. First daily log will appear here automatically._"
    else:
        rows = [
            f"Total days logged: **{len(entries)}**\n",
            "| Date | Summary | Tags |",
            "| :--- | :--- | :--- |",
        ]
        for entry in entries:
            date_str, summary, tags = parse_entry(entry)
            rel = entry.relative_to(repo_root).as_posix()
            safe_summary = summary.replace("|", "\\|")
            safe_tags = tags.replace("|", "\\|")
            rows.append(f"| [{date_str}]({rel}) | {safe_summary} | {safe_tags} |")
        table = "\n".join(rows)

    readme = readme_path.read_text(encoding="utf-8")
    if START_MARKER not in readme or END_MARKER not in readme:
        print("ERROR: INDEX markers missing in README.md", file=sys.stderr)
        return 1

    pattern = re.compile(
        re.escape(START_MARKER) + r"[\s\S]*?" + re.escape(END_MARKER),
        flags=re.MULTILINE,
    )
    updated = pattern.sub(f"{START_MARKER}\n{table}\n{END_MARKER}", readme)
    readme_path.write_text(updated, encoding="utf-8")
    print(f"Updated README.md with {len(entries)} entry(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
