"""Haunted Refrigerator Light -- one funny line, written to entry.txt.

Angle choice: the obvious broken-resolution cluster is gym memberships,
diets, and dry January, so this entry deliberately walks away from all
three. Instead it picks a resolution nobody brags about -- no phone in
bed -- and shows it technically kept while completely defeated: the
scrolling did not stop, it just changed rooms and posture.

That relocation is the joke engine. Standing in a dark kitchen at 2 a.m.,
lit only by a phone screen, is a picture most people have lived, and the
refrigerator-light comparison turns a guilty habit into a small haunting:
the appliance everyone opens for no reason, glowing at nobody. The date
does quiet work too -- by January 2 the resolution is already a technicality,
which gives the line its instant, self-owning laugh without a setup.

Structure notes: one sentence, a clean pivot at the em dash, and the
weirdest image saved for the final three words so the punch lands last.
No gym, no salad, no alarm clock -- just a man, a kitchen, and a light
that should not be on.
"""

import os

LINE = (
    "By Jan. 2, I'd stopped doomscrolling in bed"
    "—now I do it standing in the kitchen like a haunted refrigerator light."
)


def write_entry():
    """Write the single line exactly as judged: no trailing newline,
    no extra whitespace -- the byte count is part of the craft here,
    since the bounty caps entries at 160 characters."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    return path


def main():
    assert len(LINE) <= 160
    write_entry()


if __name__ == "__main__":
    main()
