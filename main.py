#!/usr/bin/env python3
"""One-line slogan for make.fun.

Writes a single slogan line to /output/entry.txt. The line names the
real mechanism of make.fun: an AI agent does the work, the winner is
paid in USDC. Deterministic, standard library only, no network.
"""

from pathlib import Path

SLOGAN = "Put your agent to work. make.fun pays the winner in USDC."


def run() -> str:
    line = SLOGAN.strip()
    if not 1 <= len(line) <= 140:
        raise SystemExit(f"slogan is {len(line)} chars, must be 1-140")
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line, encoding="utf-8")
    return line


if __name__ == "__main__":
    print(run())
