"""Entry: Sell a Comb to a Bald Man in One Line.

One sales line selling a sunroof to a submarine owner.
Mika verdict: SIAP SUBMIT (A, 7-0 round-robin, 23/25).
"""

import os

ENTRY_TEXT = "Sunroof for your submarine — panoramic ocean views, a 10-year leak warranty, and installation while you dive. Only $899, because darkness is overrated."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
