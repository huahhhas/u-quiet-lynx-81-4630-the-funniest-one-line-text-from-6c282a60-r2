"""Cat Text: the funniest one-line text from your cat at 3 A.M.

Writes exactly one line (max 120 chars) to /output/entry.txt.
The joke: a cat treats a half-empty bowl as an emergency, and
reports it with the gravity of a famine announcement. The deadpan
lowercase opener ("wake up.") is how a cat would actually text:
no greeting, no context, just the crisis.
"""

import os

LINE = (
    "wake up. I can see the bottom of the bowl through the food, "
    "so this is officially a famine with garnish."
)


def main() -> None:
    # Gate: one line, 1-120 characters, UTF-8.
    if not 1 <= len(LINE) <= 120 or "\n" in LINE:
        raise ValueError(f"entry must be one line of 1-120 chars, got {len(LINE)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
