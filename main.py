"""Write the product-photo prompt formula entry to /output/entry.txt.

The entry is one reusable fill-in prompt formula plus one filled example,
under 120 words, locking every photographic decision as a slot: product,
camera angle, lens, lighting, background and style. A gate guard checks
the 780-character and under-120-word caps before anything is written.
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


def check_gate(text: str) -> None:
    """Fail loudly if the entry ever drifts outside the gate caps."""
    assert 1 <= len(text) <= 780, f"entry is {len(text)} chars, gate is 1-780"
    assert len(text.split()) < 120, f"entry is {len(text.split())} words, cap is under 120"
    assert text.strip(), "entry must not be only whitespace"


def main() -> None:
    check_gate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
