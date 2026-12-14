#!/usr/bin/env python3
"""Battery entry: three percent, flashlight, sandwich photos."""
import os
from pathlib import Path
LINE = "Three percent left, and you spent me on flashlight, full brightness, and 400 photos of a sandwich."
assert 0 < len(LINE) <= 200 and "\n" not in LINE and LINE.endswith(".")  # battery gate
out = Path(os.environ.get("OUTPUT_DIR", "/output")); out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
