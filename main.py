"""One Line: Your Wi-Fi Router Finally Confesses.

Writes one line (70 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt:
the router's confession for dying at the worst possible moment.
One concrete scene (the cliffhanger), one motive (loneliness),
and the twist in the last words: it dies then because that is
the only time its owner ever touches it -- a reboot is the only
attention it gets.

Stdlib only. The output directory is created when missing and
never deleted: in the grader it is a mount point. The line is
written byte-exact with no trailing newline, so the artifact
stays as small as possible.
"""

import os
import sys

LINE = "I die at the cliffhanger because it's the only time you ever touch me."

MIN_CHARS = 1
MAX_CHARS = 280


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(target, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt mismatch after write", file=sys.stderr)
        return 1
    if not (MIN_CHARS <= len(written) <= MAX_CHARS) or not written.strip():
        print("entry.txt fails the 1-280 character gate", file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (len(written), target))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
