"""Entry for Late Again: The One-Line Excuse Contest."""

import os

OUTPUT_PATH = "/output/entry.txt"
EXCUSE = "Sorry I'm late — my GPS rerouted me through every life choice I've ever made, and honestly, the traffic was brutal."


def main():
    """Write the one-line excuse to the output file."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
