#!/usr/bin/env python3
"""Collect and pre-sanitize Claude Code sessions for a given local date.

Reads ~/.claude/projects/*/*.jsonl, filters entries belonging to the target
local date, strips tool/thinking noise, redacts secrets/PII, and outputs a
compact JSON summary to stdout for LLM distillation.
"""

from __future__ import annotations

import argparse
import datetime as dt
import glob
import json
import os
import re
import sys
from collections import defaultdict
from pathlib import Path

SECRET_PATTERNS: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"gh[pousr]_[A-Za-z0-9_]{20,}"), "[REDACTED_GH_TOKEN]"),
    (re.compile(r"github_pat_[A-Za-z0-9_]{20,}"), "[REDACTED_GH_PAT]"),
    (re.compile(r"sk-(?:ant-|proj-)?[A-Za-z0-9_-]{20,}"), "[REDACTED_API_KEY]"),
    (re.compile(r"AIza[0-9A-Za-z_-]{30,}"), "[REDACTED_GOOGLE_KEY]"),
    (re.compile(r"AKIA[0-9A-Z]{16}"), "[REDACTED_AWS_KEY]"),
    (re.compile(r"xox[baprs]-[0-9A-Za-z-]{10,}"), "[REDACTED_SLACK_TOKEN]"),
    (re.compile(r"eyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}"), "[REDACTED_JWT]"),
    (re.compile(r"(?i)(bearer\s+)[A-Za-z0-9._~+/=-]{16,}"), r"\1[REDACTED]"),
    (re.compile(r"(?i)((?:api[_-]?key|secret|token|password|passwd|pwd)\s*[:=]\s*['\"]?)[^\s'\",;]{6,}"), r"\1[REDACTED]"),
    (re.compile(r"-----BEGIN [A-Z ]+ PRIVATE KEY-----[\s\S]*?-----END [A-Z ]+ PRIVATE KEY-----"), "[REDACTED_PRIVATE_KEY]"),
    (re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"), "[REDACTED_EMAIL]"),
    (re.compile(r"/Users/[^/\s\"'`]+"), "~"),
    (re.compile(r"https?://[^\s)\"'>]*(?:token|key|secret|auth|sig)=[^\s&)\"'>]+", re.I), "[REDACTED_SIGNED_URL]"),
]


def redact(text: str, extra_terms: list[str]) -> str:
    for pattern, repl in SECRET_PATTERNS:
        text = pattern.sub(repl, text)
    for term in extra_terms:
        if term:
            text = re.sub(re.escape(term), "[REDACTED_LOCAL]", text, flags=re.IGNORECASE)
    return text


def load_blocklist(repo_root: Path) -> list[str]:
    bl_path = repo_root / ".local_blocklist.txt"
    if not bl_path.exists():
        return []
    terms = []
    for line in bl_path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if s and not s.startswith("#"):
            terms.append(s)
    return terms


def parse_timestamp_local(ts_str: str, local_tz: dt.tzinfo) -> dt.datetime | None:
    if not ts_str or not isinstance(ts_str, str):
        return None
    try:
        iso = ts_str.replace("Z", "+00:00")
        parsed = dt.datetime.fromisoformat(iso)
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=dt.timezone.utc)
        return parsed.astimezone(local_tz)
    except ValueError:
        return None


def extract_text(content: object) -> str:
    if isinstance(content, str):
        return content.strip()
    if isinstance(content, list):
        parts: list[str] = []
        for block in content:
            if isinstance(block, dict) and block.get("type") == "text":
                t = block.get("text", "")
                if isinstance(t, str) and t.strip():
                    parts.append(t.strip())
        return "\n".join(parts).strip()
    return ""


def main() -> int:
    parser = argparse.ArgumentParser(description="Collect sanitized Claude Code sessions for a date.")
    parser.add_argument("--date", help="Local date YYYY-MM-DD (default: today)")
    parser.add_argument("--max-chars", type=int, default=400, help="Max chars per message snippet")
    parser.add_argument("--max-messages", type=int, default=80, help="Max total messages across sessions")
    args = parser.parse_args()

    local_tz = dt.datetime.now().astimezone().tzinfo or dt.timezone.utc
    target_date = (
        dt.date.fromisoformat(args.date)
        if args.date
        else dt.datetime.now(local_tz).date()
    )

    repo_root = Path(__file__).resolve().parent.parent
    extra_terms = load_blocklist(repo_root)

    claude_projects = Path.home() / ".claude" / "projects"
    if not claude_projects.exists():
        print(json.dumps({"date": target_date.isoformat(), "sessions": [], "total_messages": 0}, ensure_ascii=False))
        return 0

    # Quick mtime pre-filter: only scan files modified on or after target_date - 1 day
    cutoff_ts = dt.datetime.combine(
        target_date - dt.timedelta(days=1), dt.time.min, tzinfo=local_tz
    ).timestamp()

    project_aliases: dict[str, str] = {}
    sessions: dict[str, dict] = {}
    total_messages = 0

    jsonl_files = sorted(
        glob.glob(str(claude_projects / "*" / "*.jsonl")),
        key=os.path.getmtime,
        reverse=True,
    )

    for filepath in jsonl_files:
        try:
            if os.path.getmtime(filepath) < cutoff_ts:
                continue
        except OSError:
            continue

        proj_dir = os.path.basename(os.path.dirname(filepath))
        sess_id = Path(filepath).stem[:8]

        try:
            with open(filepath, encoding="utf-8", errors="replace") as f:
                for line in f:
                    if total_messages >= args.max_messages:
                        break
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        obj = json.loads(line)
                    except json.JSONDecodeError:
                        continue

                    if obj.get("isSidechain"):
                        continue
                    msg_type = obj.get("type")
                    if msg_type not in ("user", "assistant"):
                        continue

                    ts_local = parse_timestamp_local(obj.get("timestamp", ""), local_tz)
                    if ts_local is None or ts_local.date() != target_date:
                        continue

                    msg = obj.get("message") or {}
                    text = extract_text(msg.get("content"))
                    if not text:
                        continue
                    # Skip noisy internal wrappers
                    if text.startswith("<command-") or text.startswith("<local-command-"):
                        continue

                    if proj_dir not in project_aliases:
                        project_aliases[proj_dir] = f"workspace_{len(project_aliases) + 1}"
                    alias = project_aliases[proj_dir]

                    key = f"{alias}:{sess_id}"
                    if key not in sessions:
                        sessions[key] = {
                            "workspace": alias,
                            "session": sess_id,
                            "messages": [],
                        }

                    cleaned = redact(text, extra_terms)
                    if len(cleaned) > args.max_chars:
                        cleaned = cleaned[: args.max_chars] + "…"

                    sessions[key]["messages"].append(
                        {
                            "time": ts_local.strftime("%H:%M"),
                            "role": msg_type,
                            "snippet": cleaned,
                        }
                    )
                    total_messages += 1
        except OSError:
            continue

        if total_messages >= args.max_messages:
            break

    result = {
        "date": target_date.isoformat(),
        "source": "claude-code",
        "session_count": len(sessions),
        "total_messages": total_messages,
        "sessions": list(sessions.values()),
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
