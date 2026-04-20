"""Status line cost meter for prowlr-cli.

Renders `spent / budget` (USD) in the TUI status bar. Reads the
running token-cost tally from OpenHarness's session state and
compares against `daily_budget_usd` from prowlr.yaml. Not wired to
any of the four hook events in hooks/events.py — status-line plugins
use a separate surface (see FORK_NOTICE "Unknowns").

Called on every status-line refresh tick.
"""
from __future__ import annotations

import sys
from pathlib import Path

CLAUDE_BB_DIR = Path("/home/anon/claude-bug-bounty")
# Budget file: <cwd>/.prowlr/budget.json  (created in v0.2)


def render(session_state: dict) -> str:
    """Return a short status-line fragment: '$1.23 / $20.00'."""
    # TODO(v0.2): implement
    #   1. spent = session_state.get('usage_usd', 0.0)
    #   2. budget = load_budget_from_prowlr_yaml()
    #   3. color red if spent/budget > 0.8, yellow > 0.5, else green
    return "$0.00 / $0.00"


if __name__ == "__main__":
    raise SystemExit(0)
