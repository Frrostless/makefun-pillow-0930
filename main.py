"""Your Pillow Texts You at Midnight - entry program.

Writes one short funny line, the midnight text a pillow would send
the person sleeping on it (within 140 characters, ending with a
period), to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and
prints it. The line was picked from a 30-candidate pool across
eight premise clusters; five finalists are committed as successive
revisions, champion last. Scaffold revision; finalist lines follow
in successive commits. Revision 6 is a final-window draft written
after the champion collapsed from R1 #30/6405 to R2 #874/8865:
an orthogonal premise (jealousy of a weighted blanket) replaces
the witness-evidence line so the final round judges a fresh entry
instead of keeping the screened score. This revision: 6, final
window, weighted blanket.
"""

import os

LINE = "You bought a weighted blanket to feel held; I have held your head for a decade and got punched for it."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
