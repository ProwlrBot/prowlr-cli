"""PreToolUse scope gate for prowlr-cli.

Fires on every tool invocation. Resolves the target from tool args
and denies execution if the asset is not in scope for the active
bug-bounty program. Uses the local programs DB so it works offline.

Wire as `type: command` hook:
  command: python /home/anon/prowlr-cli/plugins/prowlr-hooks/scope_gate.py
"""
from __future__ import annotations

import sys
from pathlib import Path

CLAUDE_BB_DIR = Path("/home/anon/claude-bug-bounty")
sys.path.insert(0, str(CLAUDE_BB_DIR / "tools"))
# from scope_checker import from_programs_db  # noqa: ERA001  (v0.2)


def check(event: dict) -> dict:
    """Return {'blocked': bool, 'reason': str} for a PreToolUse event."""
    # TODO(v0.2): implement
    #   1. extract host/URL from event['tool_input']
    #   2. checker = scope_checker.from_programs_db(active_program)
    #   3. if not checker.is_in_scope(target): return blocked
    return {"blocked": False, "reason": ""}


if __name__ == "__main__":
    raise SystemExit(0)
