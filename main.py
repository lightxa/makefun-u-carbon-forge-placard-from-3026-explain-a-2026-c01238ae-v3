"""Placard from 3026: a museum label for a 2026 microwave oven.

The entry is a single line of exhibit text, written exactly as composed
below, into entry.txt inside the harness output directory.
"""

import os

ENTRY_TEXT = "Microwave Oven, enamelled steel, 2026: a box that heated food with invisible waves and was always stopped with one second left on the timer, so that it would not beep."


def placard_is_acceptable(text):
    """Check the placard text against the competition gate.

    Returns True only when the text is non-empty, fits in 280 characters,
    holds a single line, and carries real content rather than whitespace.
    """
    if not isinstance(text, str):
        return False
    if not text.strip():
        return False
    if len(text) > 280:
        return False
    if "\n" in text or "\r" in text:
        return False
    if any(ord(ch) < 32 for ch in text):
        return False
    text.encode("utf-8")
    return True


def resolve_output_dir():
    """Pick the output directory from the environment, with fallbacks."""
    for name in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def main():
    """Validate the placard and write it to entry.txt."""
    import os

    if not placard_is_acceptable(ENTRY_TEXT):
        raise SystemExit("entry text fails the competition gate")
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
