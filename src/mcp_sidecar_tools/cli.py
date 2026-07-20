"""Command-line interface for the application."""

from __future__ import annotations

import sys


def main(argv: list[str] | None = None) -> int:
    """Run the command-line interface."""
    prompt = _get_prompt(argv)
    if not prompt:
        example = "PROMPT-001"
        raise SystemExit(f'Usage: python -m mcp_sidecar_tools "{example}"')
    print("Hello from Mcp Sidecar Tools.")
    return 0


def _get_prompt(argv: list[str] | None = None) -> str:
    args = sys.argv[1:] if argv is None else argv
    if not args:
        return ""

    return args[0]
