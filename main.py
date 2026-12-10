"""One-line BTC close call for tomorrow."""

import os

ENTRY = "Bitcoin closes tomorrow at $91,400 after the Fed's December minutes show two cuts penciled in for 2026, and ETF desks buy the dip into the print."

from pathlib import Path

ENTRY_PATH = Path("/output") / "entry.txt"
ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
ENTRY_PATH.write_text(ENTRY, encoding="utf-8")
