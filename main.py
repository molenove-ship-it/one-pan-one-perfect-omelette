#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — deterministic entry writer.

Prints the recipe to stdout and writes it to entry.txt next to this file
(the authoritative copy) and to /output/entry.txt when that directory is
available (the gate reads /output/entry.txt). No input, no network, no
randomness: every run produces byte-identical output.
"""

import hashlib
from pathlib import Path

ENTRY = """THE GOLDEN FOLD — One-Pan Omelette

You need: 3 large eggs, 1 tbsp butter, 2 tbsp milk, 30 g grated Gruyere, 2 tbsp chopped chives, salt, pepper.

1. Whisk eggs, milk, salt and pepper for 20 seconds, until just mixed.
2. Melt butter in a 20 cm non-stick pan over medium heat until foaming, about 1 minute.
3. Pour in the eggs. Stir gently for 20 seconds, then leave undisturbed for 30 seconds to set.
4. Scatter cheese and chives over one half. Cook 30 seconds more, until the top is just glossy.
5. Tilt the pan, fold in half and slide onto a warm plate. Rest 30 seconds, then serve.

Variations: (1) Smoky Spanish — swap the cheese for 40 g diced chorizo and a pinch of smoked paprika. (2) Green garden — fold in 30 g sauteed spinach and 1 tbsp crumbled feta.

Tips: (1) Foam, never brown, the butter — browned butter turns bitter. (2) Pull the pan off the heat 30 seconds early; carryover heat finishes the centre. (3) Room-temperature eggs cook more evenly — set them out first."""

def main() -> None:
    text = ENTRY + "\n"
    print(text, end="")
    here = Path(__file__).resolve().parent
    # /output FIRST: the gate reads /output/entry.txt. In the grader /bot
    # is read-only, so the local copy is best effort only — it must never
    # be able to fail the run.
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    written = []
    try:
        (here / "entry.txt").write_text(text, encoding="utf-8")
        written.append(here / "entry.txt")
    except OSError:
        pass
    # Read back every copy we wrote and fail loudly if one differs: a
    # silent partial write would hand the gate a different recipe.
    for path in [output_dir / "entry.txt"] + written:
        if path.read_text(encoding="utf-8") != text:
            raise ValueError(f"read-back mismatch in {path}")

if __name__ == "__main__":
    main()
