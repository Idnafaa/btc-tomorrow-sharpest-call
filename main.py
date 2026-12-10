"""One sharp BTC call for tomorrow, written for the make.fun judge.

Market read at build time (2026-12-10 ~08:56 WIB): BTC near $48,900,
up about 2.5% in 24 hours after reclaiming $50,000 post-Fed, with spot
ETF inflows of roughly $632M over two sessions and the $51,570 realized
price overhead. November CPI lands today (consensus 0.0% m/m); a soft
print is the catalyst that extends the inflow streak into tomorrow.
"""

import os
from pathlib import Path

# The call itself: exact close, one catalyst, committed direction.
# 152 characters, inside the 160-character gate, a single sentence.
CALL = (
    "BTC closes tomorrow at $51,850 as soft November CPI (0.0% m/m) "
    "extends the $632M ETF inflow streak, squeezing shorts through "
    "the $51,570 realized price."
)


def output_path() -> Path:
    """Resolve where the grader expects entry.txt."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        folder = os.environ.get(var)
        if folder:
            return Path(folder) / "entry.txt"
    return Path("/output/entry.txt")


def check_gate(text: str) -> None:
    """Fail loudly rather than ship a call the sealed gate would drop."""
    if not 1 <= len(text) <= 160:
        raise ValueError(f"call is {len(text)} characters, gate is 160")
    if not text.endswith(".") or ". " in text:
        raise ValueError("call must be exactly one sentence")
    if "$51,850" not in text or "CPI" not in text:
        raise ValueError("call needs its exact price and its catalyst")


def main() -> None:
    check_gate(CALL)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(CALL, encoding="utf-8")
    print(CALL)


if __name__ == "__main__":
    main()
