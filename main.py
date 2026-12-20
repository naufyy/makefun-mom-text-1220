"""One-line mom text entry.

Writes the single text message to /output/entry.txt.
The joke is the caps-lock emergency that turns out to be
nothing but a mother proud of a new keyboard skill.
"""

import os

TEXT = (
    "CALL ME WHEN YOU GET THIS. Nothing is wrong! "
    "I just learned caps lock and your sister says it looks urgent. -Mom"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
