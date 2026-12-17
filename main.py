"""Your Pillow Texts You at Midnight - entry program.

Writes one short funny line, the midnight text a pillow would send
the person sleeping on it (within 140 characters, ending with a
period), to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and
prints it. The line was picked from a 30-candidate pool across
eight premise clusters; five finalists are committed as successive
revisions, champion last. Scaffold revision; finalist lines follow
in successive commits. This revision: 5, champion, fourteen times since Tuesday.
"""

import os

LINE = "You told your sister you were 'over him' at dinner; you have said his name into me 14 times since Tuesday."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
