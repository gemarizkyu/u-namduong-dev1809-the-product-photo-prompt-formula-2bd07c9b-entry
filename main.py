"""Write the product-photo prompt formula entry to /output/entry.txt.

The entry is one reusable fill-in prompt formula plus one filled example,
under 120 words, locking every photographic decision as a slot: product,
camera angle, lens, lighting, background and style.
"""

import os

ENTRY = (
    "FORMULA: Studio e-commerce photo of [product: material + colour], "
    "centred, filling 80% of frame, [angle: 3/4 hero view], "
    "shot on [lens: 85mm at f/8], "
    "[lighting: large softbox camera-left, white bounce card right, faint rim light], "
    "[background: seamless pure-white sweep, soft contact shadow], "
    "[style: crisp catalogue realism, true colour, sharp label detail, "
    "no props, hands or added text]. Swap only the bracketed slots.\n"
    "EXAMPLE: Studio e-commerce photo of a matte sage ceramic mug, centred, "
    "filling 80% of frame, 3/4 hero view, shot on 85mm at f/8, large softbox "
    "camera-left, white bounce card right, faint rim light, seamless pure-white "
    "sweep, soft contact shadow, crisp catalogue realism, true colour, sharp "
    "label detail, no props, hands or added text."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
