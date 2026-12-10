#!/usr/bin/env python3
"""Write an original DIY perfume recipe (Baccarat Rouge 540, inspired by)
to /output/entry.txt.

The recipe is a small 10 ml home blend built from the scent's published
notes only: saffron and jasmine on top, amberwood and ambergris in the
heart, fir balsam, cedar, sugar cane, ambroxan and oakmoss in the base.
It is an original inspired-by formula, not a copy of the commercial one.
"""

import os

RECIPE = """Baccarat Rouge 540 at home: an original inspired-by blend (10 ml)

MATERIALS (perfumery suppliers / aromatherapy shops): saffron absolute, jasmine sambac absolute, amberwood, ambergris tincture, fir balsam absolute, cedarwood atlas oil, sugar cane absolute, ambroxan 10% dilution, oakmoss absolute, perfumer's alcohol, a 10 ml dark glass spray bottle.

BLEND, in this order, base first, then heart, then top (1 drop is about 0.05 ml):
Base: oakmoss 1 drop, ambroxan 4 drops, fir balsam 3 drops, cedarwood 3 drops, sugar cane 2 drops.
Heart: amberwood 4 drops, ambergris 2 drops.
Top: saffron 1 drop, jasmine 3 drops.

DILUTE: add perfumer's alcohol up to 10 ml, about 12% concentrate, eau de parfum strength. Cap and swirl gently.

MACERATE: 4 weeks in a cool, dark place; swirl twice a week. Chill and filter through a coffee filter if cloudy.

WEAR AND STORE: 1 or 2 sprays on pulse points (wrists, neck). Keep the dark bottle away from heat and light; use within 12 months."""

# The blend totals 23 drops, about 1.15 ml of concentrate, which is
# about 12% of the finished 10 ml once the alcohol is added.
assert 1 <= len(RECIPE) <= 1000, len(RECIPE)


def output_dir():
    """Resolve the output directory: MAKEFUN_OUTPUT_DIR first, then the
    shared /output if it exists and is writable, then a local output/."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main():
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote {path} ({len(RECIPE)} chars)")


if __name__ == "__main__":
    main()
