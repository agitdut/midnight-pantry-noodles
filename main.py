#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Card.

Writes one structured recipe card to /output/entry.txt.
Python standard library only; fully deterministic.
"""

import os

CARD = """Midnight Chili-Peanut Noodles (1 hungry cook, 10 minutes)
You need: 100 g spaghetti; 2 tbsp peanut butter; 1 tbsp soy sauce;
2 tsp rice vinegar (or lemon juice); 1 tsp sugar; 1 tsp chili flakes;
1 garlic clove, grated; 3 tbsp hot pasta water; 1 egg or 50 g frozen
peas (optional).
1. Boil the spaghetti in well-salted water, 1 minute less than the
packet says. Reserve 60 ml pasta water, then drain.
2. In the bowl you will eat from, whisk the peanut butter, soy,
vinegar, sugar, chili and garlic. Loosen with hot pasta water,
1 tbsp at a time, to a pourable sauce.
3. Toss the noodles through the sauce for 30 seconds until glossy;
splash in more water if it clings in clumps.
4. Top with a soft 6-minute egg, halved (or peas boiled with the pasta for the
last 2 minutes) and extra chili.
Pro tip: sauce first, noodles second. Hot pasta in a cold pan seizes
peanut butter into glue; the warm bowl keeps it silky, with no extra
pan to wash."""


def validate(card: str) -> None:
    """Fail loudly rather than write a card outside the brief."""
    text = card.strip()
    if not 600 <= len(text) <= 950:
        raise ValueError(f"card is {len(text)} chars, brief asks 600-950")
    if len(text) > 1000:
        raise ValueError("card exceeds the 1000-character hard cap")
    if text.count("\n") < 5:
        raise ValueError("card must be laid out across several lines")
    for marker in ("You need:", "1.", "2.", "3.", "4.", "Pro tip:"):
        if marker not in text:
            raise ValueError(f"card is missing required section: {marker}")


def main() -> None:
    validate(CARD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(CARD + "\n")


if __name__ == "__main__":
    main()
