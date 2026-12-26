#!/usr/bin/env python3
"""Antigravity project hook: keep the workspace memory index available across compaction."""

from __future__ import annotations

import datetime as dt
import json
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INDEX = ROOT / ".agents/rules/memory-index.md"
CONSOLIDATION_THRESHOLD = 10  # AGENTS.md sets the consolidation threshold.


def memory_files() -> list[tuple[Path, float]]:
    d = ROOT / ".memory"
    if not d.is_dir():
        return []
    return [(p, p.stat().st_mtime) for p in sorted(d.glob("*.md")) if p.is_file()]


def memory_summary(path: Path) -> str:
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        return ""
    if lines and lines[0].strip() == "---":
        for line in lines[1:20]:
            s = line.strip()
            if s == "---":
                break
            if s.startswith("description:"):
                return s[len("description:") :].strip().strip("\"'")
    for line in lines[:20]:
        s = line.strip()
        if s.startswith("#"):
            return s.lstrip("#").strip()
    return ""


def format_memory_message(files: list[tuple[Path, float]], header: str) -> str:
    lines = [header]
    if len(files) > CONSOLIDATION_THRESHOLD:
        lines.append(
            f"Note: `.memory/` has {len(files)} files (>{CONSOLIDATION_THRESHOLD}); "
            "review for redundancy. Preserve distinct decisions and evidence."
        )
    for p, mtime in files:
        ts = dt.datetime.fromtimestamp(mtime).strftime("%Y-%m-%d %H:%M")
        desc = memory_summary(p)
        suffix = f": {desc}" if desc else ""
        lines.append(f"- `{p.relative_to(ROOT)}` ({ts}){suffix}")
    return "\n".join(lines)


def sync_index() -> dict[str, object]:
    files = memory_files()
    if not files:
        INDEX.unlink(missing_ok=True)
        return {}

    message = format_memory_message(
        files, "Workspace memory index. Read relevant notes before resuming related work."
    )
    # Auto-compaction can run after PreInvocation. Keep the index in the native
    # rule set so the first response can use it without waiting for another turn.
    rule = f"---\ntrigger: always_on\n---\n{message}\n"
    if INDEX.exists() and INDEX.read_text(encoding="utf-8") == rule:
        return {}

    # Other sessions may load the rules while this one updates the index.
    INDEX.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=INDEX.parent, delete=False
    ) as tmp:
        tmp.write(rule)
    Path(tmp.name).replace(INDEX)

    # The CLI can load rules before SessionStart. Send changes to the current
    # session as well, without accumulating identical messages on every call.
    return {"injectSteps": [{"systemMessage": {"systemMessage": message}}]}


if __name__ == "__main__":
    print(json.dumps(sync_index(), ensure_ascii=False))
