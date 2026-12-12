"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

Writes one funny line, in the router's own voice, to /output/entry.txt.
Gate: UTF-8 text, 1 to 200 characters, not only white space.
"""

import os

# Final excuse: concrete router detail (device pile-up, the neighbour's
# microwave on the same band) with a democratic twist at the end.
EXCUSE = (
    "I didn't drop you — your smart fridge, 46 other devices, and the "
    "neighbour's microwave voted me off the network, and I respect democracy."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 200, len(EXCUSE)
    assert "\n" not in EXCUSE
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(EXCUSE)
    except OSError:
        # Local run outside the sandbox: fall back to ./output/entry.txt.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    main()
