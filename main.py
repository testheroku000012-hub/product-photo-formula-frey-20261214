"""Product Photo Prompt Formula: one reusable template plus one filled example.

Every photographic decision is a labelled slot with a ready-to-paste default,
so a seller swaps one or two words for a new product and changes nothing else.
The filled example resolves the same slots on a home-decor product.
"""

import os

FORMULA = (
    "FORMULA: Studio e-commerce photo of [PRODUCT], "
    "[FINISH: matte/glossy/clear], centred on [SURFACE: pale oak], "
    "seamless [BACKGROUND: warm ivory], "
    "[ANGLE: 45\u00b0 three-quarter, eye-level], [LENS: 85mm] "
    "at f/[APERTURE: 8], "
    "[LIGHTING: large softbox left at 45\u00b0 + white bounce right], "
    "[SHADOW: one soft shadow back-right], "
    "[STYLE: calm Scandinavian], "
    "[SCALE: product fills 70% of square frame], "
    "generous negative space, true colour, even exposure, "
    "controlled reflections, crisp edges/label, "
    "no hands, props, text, watermark, distortion."
)

EXAMPLE = (
    "EXAMPLE: ribbed cream ceramic bud vase filling 70% of square frame "
    "on pale oak, seamless warm ivory, 45\u00b0 three-quarter, 85mm f/8, "
    "softbox left, bounce right, one soft shadow, calm Scandinavian, "
    "glaze texture sharp, no props or text."
)

ENTRY = FORMULA + " " + EXAMPLE


def main() -> None:
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    assert len(ENTRY.split()) < 120, len(ENTRY.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
