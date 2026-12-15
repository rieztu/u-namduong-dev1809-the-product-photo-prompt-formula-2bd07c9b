#!/usr/bin/env python3
"""Emit one reusable studio product-photo prompt formula plus a filled example."""

import os
from pathlib import Path

LOCKED_SLOTS = (
    ("BACKGROUND", "seamless matte white"),
    ("LIGHTING", "softbox key left, fill right, gentle rim"),
    ("CAMERA ANGLE", "45° three-quarter, eye-level"),
    ("LENS", "85mm, f/8, tack-sharp"),
    ("STYLE", "minimalist premium catalog, true colors, soft shadow, no props, no text"),
)

EXAMPLE_PRODUCT = "a brushed-steel insulated bottle, matte sage, engraved logo"


def template_line() -> str:
    slots = ", ".join(f"[{name}: {value}]" for name, value in LOCKED_SLOTS)
    return (
        "Template: Studio e-commerce photo of "
        "[PRODUCT: material, color, key detail], centered on "
        f"{slots}."
    )


def example_line() -> str:
    values = ", ".join(value for _, value in LOCKED_SLOTS)
    return f"Example: Studio e-commerce photo of {EXAMPLE_PRODUCT}, centered on {values}."


def build_entry() -> str:
    reuse = "Reuse: change only PRODUCT; keep every locked slot identical for a consistent catalog."
    entry = "\n".join((template_line(), example_line(), reuse))
    if len(entry.split()) >= 120:
        raise ValueError("entry must stay under 120 words")
    return entry


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    destination = Path(output_dir) / "entry.txt" if output_dir else Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(build_entry() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
