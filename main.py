#!/usr/bin/env python3
"""Copy the bundled front-page image to the output directory."""
import os
import shutil
from pathlib import Path

src = Path(__file__).with_name("entry.png")
# Deterministic by construction: the same bundled bytes every run.
out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
out_dir.mkdir(parents=True, exist_ok=True)
shutil.copyfile(src, out_dir / "entry.png")
