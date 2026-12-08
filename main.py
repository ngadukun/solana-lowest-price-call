"""Solana lowest-price call for the next 24 hours.

Offline, stdlib-only. The call is grounded in the market snapshot taken
when this entry was built (SOL ~$59, 24h range $58.54-$61.05, down ~2%
on the day and ~19% on the week): $60 has been rejected repeatedly, so
the downtrend is intact and the next downside magnet is the $56.49
shelf printed on 6 Dec, above the 5 Dec capitulation low of $53.02.
"""

import os
from pathlib import Path

# Grounded market anchors (USD), from the snapshot at build time.
TODAY_LOW = 58.54         # 24h low at build time
SHELF_LOW = 56.49         # 6 Dec daily low -- next downside magnet
CAPITULATION_LOW = 53.02  # 5 Dec daily low -- credibility floor
RESISTANCE = 60.00        # repeatedly rejected

# The call: below today's low (bold), above the capitulation low
# (credible), parked just above the $56.49 shelf.
PREDICTED_LOW = 57.40

REASON = "$60 keeps rejecting and the $56.49 shelf is the next magnet"


def build_line() -> str:
    if not (CAPITULATION_LOW < PREDICTED_LOW < TODAY_LOW):
        raise ValueError("call is outside the credible band")
    if not (SHELF_LOW < PREDICTED_LOW):
        raise ValueError("call must sit above the shelf magnet")
    return f"${PREDICTED_LOW:.2f} \u2014 {REASON}"


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    return Path(__file__).resolve().parent


def main() -> None:
    line = build_line()
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
