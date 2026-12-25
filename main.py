#!/usr/bin/env python3
"""Funniest One-Line World Prediction for 2030.

A tiny deterministic program: it prints one funny yet eerily plausible
one-line prediction about everyday human life in 2030, and writes the
same line to /output/entry.txt. The same line every run.
"""

import os

PREDICTION = "By 2030, my fridge will know my diet better than I do — and I'll still be ordering takeout at 2 a.m. behind its back."


def main():
    print(PREDICTION)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PREDICTION + "\n")


if __name__ == "__main__":
    main()
