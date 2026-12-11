"""Baccarat Rouge 540: write the home recipe."""

import os

# Original inspired-by blend built only from the public notes.
RECIPE = (
    "Baccarat Rouge 540-inspired home blend (original, from public notes "
    "only). Concentrate for 10 ml: saffron tincture 0.25 ml, jasmine "
    "absolute 0.35 ml, hedione 1.1 ml, Iso E Super 0.9 ml, ambroxan "
    "(10% in DPG) 0.9 ml, amberwood-type accord 0.45 ml, fir balsam "
    "0.18 ml, cedarwood 0.3 ml, ethyl maltol (10% in DPG, the sugar-cane "
    "sweetness) 0.4 ml, oakmoss absolute 0.08 ml, DPG to 2.0 ml "
    "concentrate. Materials from perfumery suppliers (saffron tincture "
    "and absolutes online; DPG and perfumer's alcohol from soap/cosmetic "
    "suppliers). Order: dissolve ethyl maltol and ambroxan in DPG, add "
    "Iso E/hedione/amberwood, then cedar, fir, oakmoss, jasmine, saffron "
    "last. Macerate sealed and dark 10 days, shaking daily. Dilute 2 ml "
    "into 8 ml perfumer's alcohol (20%), rest 14 days, chill and filter. "
    "Apply to pulse points, patch-test first; store cool, dark, away "
    "from flame."
)


def main() -> None:
    # Faithful and mixable, inside the 1000-character gate.
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
