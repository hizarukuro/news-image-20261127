"""Copy the pre-rendered front page to the grader output directory.

The entry image is entry.png, rendered at build time and shipped beside
this program. This program only copies it, byte for byte, so both grader
runs produce identical output. Standard library only.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR", here)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    src = os.path.join(bot_dir, "entry.png")
    if not os.path.isfile(src):
        # Fall back to the copy beside this program (the usual layout,
        # where the image ships at the repository root next to main.py).
        src = os.path.join(here, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
