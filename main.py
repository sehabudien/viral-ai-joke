"""Viral AI One-Line Jokes entry.

Writes one original joke, a single line well under the 280-character cap,
to /output/entry.txt for the house judge.
"""

import os

JOKE = (
    "AI can pass the bar exam, write my code, and plan my wedding, "
    "but still makes me click every traffic light to prove "
    "I'm not the robot."
)


def main() -> None:
    assert "\n" not in JOKE
    assert 1 <= len(JOKE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(JOKE + "\n")


if __name__ == "__main__":
    main()
