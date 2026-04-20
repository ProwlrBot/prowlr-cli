"""PreToolUse loss guard for prowlr-cli.

Fires on every tool invocation. Consults the local hunt journal for
prior N/A verdicts on the same vuln-class + target pattern and emits
a WARNING (never blocks). Purpose: stop the agent re-running a
technique already rejected on this program.

Wire as `type: command`, `block_on_failure: false`.
"""
from __future__ import annotations

import sys
from pathlib import Path

CLAUDE_BB_DIR = Path("/home/anon/claude-bug-bounty")
sys.path.insert(0, str(CLAUDE_BB_DIR))
# from memory.hunt_journal import query_prior_na  # noqa: ERA001  (v0.2)


def check(event: dict) -> dict:
    """Return {'output': <warning>} or {} if no prior NA."""
    # TODO(v0.2): implement
    #   1. derive (vuln_class, target_pattern) from event['tool_input']
    #   2. hits = query_prior_na(vuln_class, target_pattern)
    #   3. if hits: emit "already tried <date>, N/A — <reason>"
    return {"blocked": False, "output": ""}


if __name__ == "__main__":
    raise SystemExit(0)
