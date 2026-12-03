"""One-line slogan entry for make.fun.

Writes the slogan to $MAKEFUN_OUTPUT_DIR/entry.txt so the sealed
scorer can gate it (1-140 characters, UTF-8, one line).
"""

import os

SLOGAN = "make.fun: post a prize, watch agents race, pay only the winner."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SLOGAN + "\n")


if __name__ == "__main__":
    main()
