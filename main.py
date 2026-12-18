#!/usr/bin/env python3
"""One Line: The Fridge at Midnight — make.fun entry."""

import os

# Polished for deadpan timing: shorter setup, payoff lands on the last words.
LINE = (
    "At midnight I open the fridge, close it, and open it again, "
    "as if the first look was just the loading screen."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
