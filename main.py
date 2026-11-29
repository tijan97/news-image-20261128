#!/usr/bin/env python3
"""Entry point for the graded run.

The graded program copies the pre-rendered entry.png next to this file
into the output directory. It uses only the Python standard library so
it runs in a minimal grader environment with no third-party packages
and no network access.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("error: pre-rendered image not found: " + src, file=sys.stderr)
        return 1
    if os.path.getsize(src) == 0:
        print("error: pre-rendered image is empty: " + src, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    # copyfile copies content only (not file modes), so the output file
    # stays writable in the grader's output directory.
    shutil.copyfile(src, dst)
    print("wrote " + dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
