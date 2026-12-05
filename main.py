"""The World on One Day - Friday 4 December 2026.

A one-image newspaper summing up 4 December 2026 in 42 stories:
15 drawn hero stories plus 27 stories in brief, a numbers strip,
a UTC timeline, a numbered world map and a date check.

The artwork is pre-rendered as entry.png (1024x1024) in this repo.
This entrypoint only copies it to the grader's output directory.
Standard library only.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(os.path.dirname(here), "acct023-out")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, dest)
    copied = os.path.getsize(dest)
    expected = os.path.getsize(source)
    if copied != expected:
        print("size mismatch: copied %d, expected %d" % (copied, expected),
              file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (dest, copied))
    return 0


if __name__ == "__main__":
    sys.exit(main())
