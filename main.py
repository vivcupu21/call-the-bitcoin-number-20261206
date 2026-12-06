"""Call the Bitcoin number.

Writes one Bitcoin price call -- a definite price for 00:00 UTC on
8 December 2026 plus one sentence of causal reasoning -- to
$MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only. No network, no files read, no randomness: the call is
fixed, so the program is deterministic and reproducible.
"""

import os

ENTRY = (
    "Bitcoin is $44,120 at 00:00 UTC on 8 December 2026 because the "
    "flush to $40,833 wiped out leveraged longs and $9 billion of "
    "realized losses, so the bounce stalls just under the $45,000 "
    "round level while thin weekend liquidity keeps buyers from "
    "chasing it higher."
)


def main() -> None:
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
