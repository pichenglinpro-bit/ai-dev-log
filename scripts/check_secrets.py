#!/usr/bin/env python3
"""Scan markdown files in the repo for potential secrets or PII before committing.

Exits with code 0 if clean, 1 if any match is found.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("GitHub token", re.compile(r"gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,}")),
    ("API key (sk-)", re.compile(r"sk-(?:ant-|proj-)?[A-Za-z0-9_-]{20,}")),
    ("Google API key", re.compile(r"AIza[0-9A-Za-z_-]{30,}")),
    ("AWS Access Key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("Slack token", re.compile(r"xox[baprs]-[0-9A-Za-z-]{10,}")),
    ("Private key block", re.compile(r"-----BEGIN [A-Z ]+ PRIVATE KEY-----")),
    ("JWT", re.compile(r"eyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}")),
    ("Hardcoded secret assignment", re.compile(r"(?i)(?:api[_-]?key|secret|password|passwd)\s*[:=]\s*['\"]?[^\s'\",;]{8,}")),
    ("Personal email", re.compile(r"[A-Za-z0-9._%+-]+@(?!users\.noreply\.github\.com|example\.com)[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("macOS home path", re.compile(r"/Users/[A-Za-z0-9._-]+")),
]


def load_blocklist(repo_root: Path) -> list[str]:
    bl_path = repo_root / ".local_blocklist.txt"
    if not bl_path.exists():
        return []
    return [
        line.strip()
        for line in bl_path.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.strip().startswith("#")
    ]


def scan_file(path: Path, blocklist: list[str]) -> list[str]:
    findings: list[str] = []
    text = path.read_text(encoding="utf-8", errors="replace")
    for lineno, line in enumerate(text.splitlines(), start=1):
        for label, pat in PATTERNS:
            if pat.search(line):
                findings.append(f"{path}:{lineno}: matched [{label}]")
        for term in blocklist:
            if re.search(re.escape(term), line, flags=re.IGNORECASE):
                findings.append(f"{path}:{lineno}: matched local blocklist term")
    return findings


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    blocklist = load_blocklist(repo_root)

    targets = [Path(arg) for arg in sys.argv[1:]] if len(sys.argv) > 1 else [
        repo_root / "README.md",
        *sorted((repo_root / "daily").glob("**/*.md")),
    ]

    all_findings: list[str] = []
    for t in targets:
        if t.exists() and t.is_file():
            all_findings.extend(scan_file(t, blocklist))

    if all_findings:
        print("SECRET/PII CHECK FAILED:", file=sys.stderr)
        for item in all_findings:
            print(f"  - {item}", file=sys.stderr)
        return 1

    print(f"OK: scanned {len([t for t in targets if t.exists()])} file(s), no secrets or PII detected.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
