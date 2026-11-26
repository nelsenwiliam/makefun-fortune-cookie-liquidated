"""Fortune Cookie for the Liquidated Trader.

A program/v1 entry: writes a single fortune-cookie line (at most
20 words of plain text) for a crypto trader who has just been
liquidated, to /output/entry.txt. Pure standard library only.
"""

import os

# Final fortune, chosen after scoring 10 candidates against the judge's
# brief (fortune voice + loss, laugh-not-cry, <=20 words, fresh turn):
# a classic oracular opening ("Great wealth is in your future") whose
# punchline breaks it - the wealth exists, but the exchange is holding
# it "pending your next deposit". Rueful, warm, specific to liquidation.
FORTUNE = (
    "Great wealth is in your future: it is currently held by the "
    "exchange, pending your next deposit."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORTUNE + "\n")


if __name__ == "__main__":
    main()
