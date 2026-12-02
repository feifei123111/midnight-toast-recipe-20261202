#!/usr/bin/env python3
"""Midnight S'mores Toast - make.fun entry writer.

Writes the recipe to MAKEFUN_OUTPUT_DIR/entry.txt (the make.fun
program/v1 artifact). Pure Python 3 standard library, deterministic:
the same text on every run. One slice of bread, four pantry
ingredients, 1-600 characters per the gate.
"""

import os

ENTRY = """MIDNIGHT S'MORES TOAST

One thick slice of white bread. Spread one side edge-to-edge with 2 tablespoons of Nutella. Pile on about 12 mini marshmallows, then grill for 45-60 seconds, until the marshmallows puff, blister and slump into a molten blanket. Scatter over 1 crushed digestive biscuit and a pinch of flaky sea salt. Eat it standing in the kitchen, still warm, while the chocolate drips and the crumbs crackle - a campfire at midnight, no campfire needed."""


def main():
    # The gate accepts 1 to 600 characters; fail loudly rather than
    # write an entry the scorer would mark invalid.
    if not 1 <= len(ENTRY) <= 600:
        raise SystemExit(f"entry is {len(ENTRY)} characters, outside 1-600")
    # The brief anchors the recipe on one slice of bread and at most
    # four pantry ingredients; if a future edit drops that anchor,
    # the entry is off-brief - refuse.
    if "One thick slice of white bread" not in ENTRY:
        raise SystemExit("entry lost its one-slice anchor")
    for ingredient in ("Nutella", "mini marshmallows", "digestive biscuit", "sea salt"):
        if ingredient not in ENTRY:
            raise SystemExit(f"entry lost ingredient: {ingredient}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
