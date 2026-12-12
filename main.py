"""Your Wallet the Day After Payday: One Honest Line.

Gate format: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
one line, in the wallet's own voice, naming the exact purchase that
emptied it. This entry names the $300 frog coin.
"""
import os

MAX_CHARS = 200

LINE = (
    "You fed me a whole paycheck, then wired $300 to a coin named after a frog "
    "'before it moons.' The frog has the money. I have the screenshot and 43 "
    "cents. Call me evidence, not a wallet."
)


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, gate allows 1-{MAX_CHARS}"
    assert "\n" not in LINE, "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
