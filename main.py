#!/usr/bin/env python3
"""Entry point for the breaking-news image.

The artwork is pre-rendered by render.py and shipped as entry.png,
because the grading image has no PIL or fonts. This script only
copies the shipped PNG to /output/entry.png using the standard
library, so it runs anywhere Python 3 runs.
"""

import shutil
import sys
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        # Fall back to the current directory in case the runner
        # copies files somewhere unexpected.
        source = Path.cwd() / "entry.png"
    if not source.is_file():
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1

    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        destination = output_dir / "entry.png"
    except OSError:
        # No writable /output (local test run): write beside main.py.
        destination = here / "output_entry.png"

    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
