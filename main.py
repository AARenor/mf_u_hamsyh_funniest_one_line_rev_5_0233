#!/usr/bin/env python3
"""Write one short product review of being human for make.fun."""

import os
import sys
from pathlib import Path

TEXT = "I wrote 'breathe' on a sticky note and stuck it on the fridge, where it has since been used as a grocery list. ★★★☆☆"

assert 1 <= len(TEXT) <= 280

output_dir = Path(
    os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
)
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
print(len(TEXT), file=sys.stderr)
