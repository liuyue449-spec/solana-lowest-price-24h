"""Predict Solana's lowest price in the next 24 hours.

Writes one line to <output-dir>/entry.txt (default /output): a single
predicted lowest SOL price in USD for the next 24 hours, followed by a few
words on why.

The output directory can be overridden for local runs without touching the
sandbox default:

    MAKEFUN_OUTPUT_DIR=/tmp/run1 python3 main.py
    python3 main.py --output /tmp/run1

The call is fixed and deterministic: no network, no clock, no randomness,
so every run produces the identical line.

The number: $54.85.
Why that number: SOL traded near $59.84 on 2026-12-08, down about 17% over
seven days, with the day's low at $58.68. The slide has already broken $60;
the next leg down retests the 2026-12-05 flush zone, whose low printed at
$53.02. $54.85 sits inside that zone, below today's low but above the flush
low: a bold, checkable bottom, not a hedge.

The line is validated before it is written: UTF-8 text, 1 to 180 characters,
not only whitespace, matching the competition gate.
"""

import argparse
import os
import sys

PREDICTION = (
    "SOL bottoms at $54.85 in the next 24 hours \u2014 the 7-day -17% slide "
    "breaks today's $58.68 low and retests the Dec 5 $53.02 flush zone."
)

DEFAULT_OUTPUT_DIR = "/output"


def resolve_output_dir(cli_output: str | None) -> str:
    """Pick the output directory: --output beats MAKEFUN_OUTPUT_DIR beats /output."""
    if cli_output:
        return cli_output
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        return env_dir
    return DEFAULT_OUTPUT_DIR


def validate(text: str) -> None:
    """Enforce the competition gate: 1-180 chars of non-blank UTF-8 text."""
    text.encode("utf-8")
    if not (1 <= len(text) <= 180):
        raise ValueError(f"entry must be 1-180 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        default=None,
        help="Output directory holding entry.txt (default: $MAKEFUN_OUTPUT_DIR or /output)",
    )
    args = parser.parse_args(argv)
    validate(PREDICTION)
    output_dir = resolve_output_dir(args.output)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PREDICTION + "\n")
    print(f"wrote {path} ({len(PREDICTION)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
