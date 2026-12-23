#!/usr/bin/env python3
"""Write the innocent-cat picture to /output/entry.png.

The picture (cat.png, beside this file) shows a tabby sitting calmly on a
kitchen counter beside a freshly knocked-over coffee mug, one paw frozen
mid-air, wearing total innocence.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "cat.png")
    if not os.path.isfile(source):
        raise FileNotFoundError(f"cat.png not found beside main.py: {source}")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    shutil.copyfile(source, os.path.join(output_dir, "entry.png"))


if __name__ == "__main__":
    main()
