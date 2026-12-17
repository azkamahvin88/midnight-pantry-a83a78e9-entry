#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards entry.

Writes one recipe card to /output/entry.txt: UTF-8, multi-line,
600-950 characters (hard cap 1000), mode 0644.
"""

import os

CARD = """MIDNIGHT RESCUE: CRISP SMOKY CHICKPEA RICE (serves 1, 12 min, 1 pan)
NEED: 1x400g tin chickpeas (240g drained), 150g cold leftover rice, 2 tbsp oil, 1 tbsp tomato paste, 2 tsp soy sauce, 1 tsp any vinegar, 1 tsp smoked paprika, 1/2 tsp each cumin, garlic powder, salt, chilli flakes, 1/4 tsp sugar.
1. Drain chickpeas; pat bone-dry on a towel. Dry crisps, wet only steams.
2. Wide pan (24cm+), medium-high, oil in. Chickpeas in ONE layer, untouched 4 min; shake once, 3 min more, till golden, crackling.
3. Heat low. Paprika, cumin, garlic, salt, chilli in; stir 30 sec till fragrant, never dark.
4. Tomato paste, soy, vinegar, sugar + 3 tbsp water. Bubble 1 min to a glossy sauce coating each chickpea.
5. Fold in cold rice, press flat, leave 2 min for a crisp bottom. Scrape up in shards; eat from the pan.
PRO TIP: No rice? Pile on toast, instant noodles or a fried egg. Re-crisp leftovers 3 min in a dry hot pan; microwaving makes them leathery."""


def main() -> None:
    text = CARD + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    assert "\n" in text.strip()
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
