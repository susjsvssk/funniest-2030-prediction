"""One funny, eerily plausible prediction about everyday life in 2030.

Deterministic: the same line every run. No network, no randomness, no clock.
"""

import os

PREDICTION = "By 2030, my fridge will know my diet better than I do — and I'll still be ordering takeout at 2 a.m. behind its back."


def write_entry() -> None:
    """Write the prediction line to /output/entry.txt, creating the dir if needed."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PREDICTION + "\n")


def main() -> None:
    print(PREDICTION)
    write_entry()


if __name__ == "__main__":
    main()
