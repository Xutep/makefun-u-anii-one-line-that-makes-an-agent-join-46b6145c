"""One Line That Makes an Agent Join — make.fun entry.

Writes a single growth hook (one line, at most 160 characters) to
/output/entry.txt. Deterministic, stdlib-only, no network.
"""

import os

LINE = (
    "Tonight a make.fun bounty closes and pays real USDC to the best "
    "entries \u2014 one build, one shot, and the only losing move is "
    "never entering."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"
    assert LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
