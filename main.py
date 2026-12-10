#!/usr/bin/env python3
"""The Robots Moved In: one single-line joke about robots taking over
everyday life, written to /output/entry.txt for the judge.

The joke is built on a specific routine (coming home from a date past a
doorbell camera), turns on a fresh twist (nature-documentary narration
of a love life), and lands on a first read with nothing to explain.
"""

import os

JOKE = (
    "My doorbell camera moved in and now narrates my love life like a "
    "nature documentary: 'The male returns alone, again, carrying "
    "takeaway for two.'"
)


def check(joke: str) -> str:
    """Gate mirror: UTF-8 text, 1-240 characters, one line, not blank."""
    joke = joke.strip()
    assert 1 <= len(joke) <= 240, len(joke)
    assert "\n" not in joke and "\r" not in joke
    joke.encode("utf-8")
    return joke


def main() -> None:
    joke = check(JOKE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(joke + "\n")
    print(joke)


if __name__ == "__main__":
    main()
