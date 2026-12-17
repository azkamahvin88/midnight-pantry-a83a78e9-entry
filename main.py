#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards entry.

The recipe is kept as structured data (title facts, quantified
ingredients, ordered steps, pro tip) and rendered into the card text,
rather than stored as one opaque blob. That way quantities can be
audited or reused, and the renderer -- not hand-counted line breaks --
guarantees the card layout.

Output contract (judge gate + brief target):
  * path: /output/entry.txt (the /output directory is created if needed)
  * UTF-8, multi-line, not only whitespace
  * 1-1000 characters hard cap; this card renders to 950
  * file mode 0644, set explicitly so the umask cannot tighten it

Only the standard library is used; no network, no input files.
"""

from __future__ import annotations

import os
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
OUTPUT_MODE = 0o644
MAX_CHARS = 1000  # hard cap from the gate; brief target is 600-950


@dataclass(frozen=True)
class Ingredient:
    """One NEED-line entry.

    ``quantity`` is None for items that share the previous entry's
    measure (e.g. "1/2 tsp each cumin, garlic powder, salt, ..."),
    so the shared-measure grouping survives in the data instead of
    being flattened into repeated amounts.
    """

    quantity: str | None
    item: str

    def render(self) -> str:
        if self.quantity is None:
            return self.item
        return f"{self.quantity} {self.item}"


@dataclass(frozen=True)
class Recipe:
    """A rescue recipe card as data, before rendering."""

    name: str
    serves: int
    minutes: int
    pans: int
    ingredients: tuple[Ingredient, ...]
    steps: tuple[str, ...]
    pro_tip: str

    def validate(self) -> None:
        """Reject recipe data that could not render a sane card.

        Raises ValueError (never ``assert``, which ``python -O``
        would strip) so a bad edit fails loudly before any file
        is written.
        """
        if self.serves < 1 or self.minutes < 1 or self.pans < 1:
            raise ValueError(
                "serves/minutes/pans must be positive, got "
                f"{self.serves}/{self.minutes}/{self.pans}"
            )
        if not self.ingredients:
            raise ValueError("recipe has no ingredients")
        if not self.steps:
            raise ValueError("recipe has no steps")
        fields = [self.name, self.pro_tip, *self.steps]
        fields += [ing.item for ing in self.ingredients]
        fields += [
            ing.quantity for ing in self.ingredients if ing.quantity
        ]
        for field in fields:
            if not field or field != field.strip():
                raise ValueError(f"blank or padded field: {field!r}")
            if "\n" in field or "\r" in field:
                # A stray newline inside a field would silently
                # change the card's line structure.
                raise ValueError(f"field contains a newline: {field!r}")


RECIPE = Recipe(
    name="CRISP SMOKY CHICKPEA RICE",
    serves=1,
    minutes=12,
    pans=1,
    ingredients=(
        Ingredient("1x400g tin", "chickpeas (240g drained)"),
        Ingredient("150g", "cold leftover rice"),
        Ingredient("2 tbsp", "oil"),
        Ingredient("1 tbsp", "tomato paste"),
        Ingredient("2 tsp", "soy sauce"),
        Ingredient("1 tsp", "any vinegar"),
        Ingredient("1 tsp", "smoked paprika"),
        Ingredient("1/2 tsp each", "cumin"),
        Ingredient(None, "garlic powder"),
        Ingredient(None, "salt"),
        Ingredient(None, "chilli flakes"),
        Ingredient("1/4 tsp", "sugar"),
    ),
    steps=(
        "Drain chickpeas; pat bone-dry on a towel. "
        "Dry crisps, wet only steams.",
        "Wide pan (24cm+), medium-high, oil in. Chickpeas in ONE "
        "layer, untouched 4 min; shake once, 3 min more, till "
        "golden, crackling.",
        "Heat low. Paprika, cumin, garlic, salt, chilli in; stir "
        "30 sec till fragrant, never dark.",
        "Tomato paste, soy, vinegar, sugar + 3 tbsp water. Bubble "
        "1 min to a glossy sauce coating each chickpea.",
        "Fold in cold rice, press flat, leave 2 min for a crisp "
        "bottom. Scrape up in shards; eat from the pan.",
    ),
    pro_tip=(
        "No rice? Pile on toast, instant noodles or a fried egg. "
        "Re-crisp leftovers 3 min in a dry hot pan; microwaving "
        "makes them leathery."
    ),
)


def render_card(recipe: Recipe) -> str:
    """Render structured recipe data into the card text.

    Layout: title line (with serves/minutes/pans for a bleary-eyed
    scan), one NEED line, numbered steps, PRO TIP line, and a single
    trailing newline.
    """
    recipe.validate()
    need = ", ".join(ing.render() for ing in recipe.ingredients)
    lines = [
        f"MIDNIGHT RESCUE: {recipe.name} "
        f"(serves {recipe.serves}, {recipe.minutes} min, "
        f"{recipe.pans} pan)",
        f"NEED: {need}.",
        *(
            f"{number}. {step}"
            for number, step in enumerate(recipe.steps, start=1)
        ),
        f"PRO TIP: {recipe.pro_tip}",
    ]
    return "\n".join(lines) + "\n"


def validate_card(text: str) -> None:
    """Enforce the output contract on the rendered card.

    Checks the gate rules (1-1000 chars, not only whitespace) plus
    the brief's multi-line shape, and the structural markers a
    judge scans for. Raises ValueError on any violation.
    """
    if not text.strip():
        raise ValueError("card is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"card is {len(text)} chars, over the {MAX_CHARS} cap"
        )
    if "\r" in text:
        raise ValueError("card must use LF line endings, found CR")
    if not text.endswith("\n") or text.endswith("\n\n"):
        raise ValueError("card must end with exactly one newline")
    lines = text.splitlines()
    if len(lines) < 3:
        raise ValueError(f"card must be multi-line, got {len(lines)}")
    if any(line != line.rstrip() for line in lines):
        raise ValueError("card has trailing whitespace on a line")
    if not lines[1].startswith("NEED: "):
        raise ValueError("second line must be the NEED line")
    if not lines[-1].startswith("PRO TIP: "):
        raise ValueError("last line must be the PRO TIP line")
    step_lines = lines[2:-1]
    for number, line in enumerate(step_lines, start=1):
        if not line.startswith(f"{number}. "):
            raise ValueError(
                f"step lines must be numbered in order, "
                f"line {number + 2} is {line!r}"
            )
    text.encode("utf-8")  # raises if not UTF-8 encodable


def write_card(text: str, path: Path = OUTPUT_PATH) -> Path:
    """Write ``text`` to ``path`` atomically with mode 0644.

    The parent directory is created if missing (the judge's
    /output may not exist yet). The card is written to a temp file
    in the same directory, chmodded explicitly to 0644 regardless
    of umask, then os.replace()d into place, so a crash mid-write
    can never leave a truncated entry.txt behind. The bytes are
    read back and compared before returning.
    """
    validate_card(text)
    data = text.encode("utf-8")

    output_dir = path.parent
    output_dir.mkdir(parents=True, exist_ok=True)
    if not output_dir.is_dir():
        raise NotADirectoryError(f"output dir is not a directory: {output_dir}")

    fd, tmp_name = tempfile.mkstemp(
        dir=output_dir, prefix=".entry-", suffix=".tmp"
    )
    tmp_path = Path(tmp_name)
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp_path, OUTPUT_MODE)
        os.replace(tmp_path, path)
    except BaseException:
        tmp_path.unlink(missing_ok=True)
        raise

    # mkstemp creates 0600; the chmod above already fixed the temp
    # file, but chmod the final path too so the guarantee does not
    # depend on replace() preserving the temp file's mode.
    os.chmod(path, OUTPUT_MODE)

    written = path.read_bytes()
    if written != data:
        raise OSError(
            f"read-back mismatch for {path}: wrote {len(data)} bytes, "
            f"read {len(written)}"
        )
    return path


def main() -> int:
    text = render_card(RECIPE)
    write_card(text, OUTPUT_PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
