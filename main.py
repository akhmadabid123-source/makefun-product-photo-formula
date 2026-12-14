#!/usr/bin/env python3
"""The Product Photo Prompt Formula - make.fun entry.

Writes one reusable fill-in prompt formula plus one filled example to
/output/entry.txt (gate: UTF-8, 1-780 characters, under 120 words).
Standard library only, no network, deterministic.
Locally: MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os

ENTRY = (
    "FORMULA - swap 1-2 words per bracket, keep the rest: Studio "
    "e-commerce photo of [PRODUCT: material+color+finish], centered on "
    "[BACKGROUND: color+surface], [ANGLE: degrees+height], [LENS: mm], "
    "[LIGHTING: key direction+modifier+fill], [STYLE: mood+one prop]; "
    "fills 80% of frame, true-to-life color, sharp front label, no "
    "glare, soft contact shadow, square crop, no hands, no added text. "
    "EXAMPLE: Studio e-commerce photo of a 750ml matte-black steel "
    "bottle, centered on warm-white seamless paper, 45-degree "
    "three-quarter at product height, 85mm, large softbox upper-left + "
    "white bounce card right, minimal spa style on pale stone; fills "
    "80% of frame, true-to-life color, sharp front logo, no glare, "
    "soft contact shadow, square crop, no hands, no added text."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
