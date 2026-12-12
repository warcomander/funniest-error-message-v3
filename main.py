#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins - entry program.

Writes the single-sentence error message to <output>/entry.txt.
Deterministic, no network, no secrets, no dependencies.
The joke: a human proves it is not a robot and gets called one anyway.
"""
import os
from pathlib import Path

LINE = (
    "Error 0xCAPTCHA_FAILED: I clicked every traffic light in 9 photos "
    "and the website still insists I am the robot."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
