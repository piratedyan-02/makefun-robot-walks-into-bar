#!/usr/bin/env python3
"""Entry for make.fun bounty by @piratedyan-02. Deterministic."""
import os
from pathlib import Path

TEXT = 'A robot walks into a bar, orders a screwdriver, and says, "Make it a double — I\'m having an identity crisis and a loose bolt."'

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
