#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — make.fun entry.

Writes the winning recipe text to /output/entry.txt.
Python 3.13, stdlib only, deterministic, no network,
reads no files outside this repo.
"""

import os
import stat

TEXT = (
    "Hi judge — one pack, one bowl, zero shortcuts. Warm 1 tsp toasted "
    "sesame oil in a pot on medium heat 30 sec, bloom 1 tbsp chilli crisp "
    "in it until it sizzles. Add 500ml water; stir in the seasoning sachet, "
    "1 tsp fish sauce and ½ tsp sugar. Poach 100g thin-sliced chicken breast "
    "3 min on medium heat; lift out. Cook 1 pack chicken instant noodles in "
    "it for 2 min 30 sec, lid off. Add 60g bean sprouts and 2 sliced spring "
    "onions for the last 30 sec. Serve with the chicken and 1 egg — boiled "
    "separately for 6 min, peeled, halved — top with 1 tsp crispy garlic, "
    "1 tsp sesame seeds and a lime wedge; squeeze ½ lime over all. "
    "Variations: (1) swap chicken for 120g cubed firm tofu, pan-fried "
    "2 min; (2) swap lime for 1 tbsp rice vinegar plus 2 tbsp pickled "
    "shallot. Tips: (1) taste the broth first — salty, sour and hot all at "
    "once means ready; (2) lime goes in off the heat so the sour stays "
    "bright; (3) noodles 2 min 30 sec max, eat at once — never soggy."
)


def main() -> None:
    if not TEXT.strip() or not 1 <= len(TEXT) <= 1000:
        raise ValueError("entry text must be 1-1000 non-whitespace chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = TEXT.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
