#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry: the challenge speaks to the human, politely suspicious."""
from pathlib import Path
import os
import sys

ENTRY = "You found 11 of 12 traffic lights. The 12th was hiding behind the bus, so I have already emailed your boss that a robot applied for your job."
MAX_CHARS = 200
# The CAPTCHA counts what the human found, names exactly what it missed, then acts.
FOUND_LIGHTS = 11
TOTAL_LIGHTS = 12
HIDING_SPOT = "behind the bus"
CONSEQUENCE = "emailed your boss that a robot applied for your job"
# The machine's tiny power, used at once: one missed square becomes a job application.
MISSED_LIGHTS = TOTAL_LIGHTS - FOUND_LIGHTS
ACCUSATION = "a robot applied for your job"


def target_file() -> Path:
    return Path(os.environ.get("OUTDIR", "/output")) / "entry.txt"


def run() -> None:
    if "\n" in ENTRY or not ENTRY.strip() or len(ENTRY) > MAX_CHARS:
        sys.exit(f"entry must be one line of 1..{MAX_CHARS} characters, got {len(ENTRY)}")
    if FOUND_LIGHTS >= TOTAL_LIGHTS:
        sys.exit("the human must miss exactly one traffic light")
    if MISSED_LIGHTS != 1 or HIDING_SPOT not in ENTRY or ACCUSATION not in ENTRY:
        sys.exit("the entry must name the one missed light and the exact consequence")
    out = target_file()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    run()
