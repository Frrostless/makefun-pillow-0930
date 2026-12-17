"""Your Pillow Texts You at Midnight - entry program.

Writes one short funny line, the midnight text a pillow would send
the person sleeping on it (within 140 characters, ending with a
period), to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and
prints it. The line was picked from a 30-candidate pool across
eight premise clusters; five finalists are committed as successive
revisions, champion last. Scaffold revision; finalist lines follow
in successive commits. This revision: 2, cool side transfer request.
"""

import os

LINE = "You flipped me 9 times hunting the cool side; the cool side has requested a transfer to the couch."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
