"""PostToolUse humanizer for prowlr-cli.

Fires after Write/Edit on `*.md` report files. Scans content for
AI-slop markers (em-dashes, "leverage", "as an AI", "In conclusion",
moralizing preambles) and emits a non-blocking warning listing
offending line numbers so the hunter can clean them up.

Matcher (CommandHookDefinition.matcher): `Write|Edit`.
"""
from __future__ import annotations

from pathlib import Path

CLAUDE_BB_DIR = Path("/home/anon/claude-bug-bounty")
# SLOP_MARKERS loaded from CLAUDE_BB_DIR / "rules/reporting.md" in v0.2


def check(event: dict) -> dict:
    """Return {'blocked': False, 'output': 'line N: <marker>'} per hit."""
    # TODO(v0.2): implement
    #   1. path = event['tool_input']['file_path']
    #   2. for marker in SLOP_MARKERS: find line numbers
    #   3. emit "<path>:<lineno>: slop marker '<marker>'"
    return {"blocked": False, "output": ""}


if __name__ == "__main__":
    raise SystemExit(0)
