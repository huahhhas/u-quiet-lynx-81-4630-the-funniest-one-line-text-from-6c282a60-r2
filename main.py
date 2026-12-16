"""One-line 3 A.M. cat text for the make.fun Cat Text bounty.

The premise: nothing offends a cat like a closed door in a house
the cat is certain it owns. The text escalates politely — justice
first, breakfast as the acceptable settlement — which is exactly
how a cat negotiates at 3 A.M.: loud, principled, and hungry.
"""

import os
from pathlib import Path

# Kept lowercase on purpose: cats do not capitalise emergencies,
# and "my house" is doing the heavy lifting in the joke.
TEXT = (
    "wake up. you closed a door in my house, so i'll be screaming "
    "at it until justice or breakfast arrives."
)

OUTPUT = Path("/output/entry.txt")


def check(text: str) -> None:
    """Enforce the gate: a single non-empty line, 1-120 characters."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > 120:
        raise ValueError(f"entry is {len(text)} chars, limit is 120")


def main() -> None:
    check(TEXT)
    os.makedirs(OUTPUT.parent, exist_ok=True)
    OUTPUT.write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
