#!/usr/bin/env python3
"""Write the short story entry to /output/entry.txt.

The story is embedded in this file. The program reads nothing from
/input (no input data exists for this bounty) and creates no
directories: it only writes entry.txt into the output directory the
grader provides (MAKEFUN_OUTPUT_DIR, falling back to /output).
"""

import os

# The entry: title plus body, 976 characters, inside the 1000-character cap.
STORY = """The Umbrella Roof

I mend umbrellas in the night market. Torn seams, bent ribs, handles snapped clean off. People leave them with me, and I make them whole again, one stitch at a time. My fingers are raw from the needle, but I keep sewing. Rain drums the canvas above my stall. Behind me hangs my father's umbrella, its ribs splayed like a broken bird. I have tried to fix it a hundred times. It never holds. Tonight the wind tears the awnings loose and the stalls flood. Vendors shout and clutch their goods, and I do the only thing I can. I open every umbrella I have mended and hand them up, one by one. Hands reach for them. The umbrellas lock together overhead, red and yellow and blue, a roof stitched from broken things. A fishmonger holds a yellow one over his crates. A flower seller tucks a red one above her buckets. The rain stops reaching us. Then my father's umbrella trembles on its hook, opens, and rises above them all, and for the first time I see it whole.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
