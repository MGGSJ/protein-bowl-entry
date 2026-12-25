"""Entry for the make.fun five-minute high-protein bowl competition.

Writes the one-line recipe to /output/entry.txt (override the directory
with MAKEFUN_OUTPUT_DIR for local testing).
"""

import os
from pathlib import Path

ENTRY = (
    "Fork-mash a can of tuna with Greek yogurt, mustard, pickles, lemon "
    "and hot sauce over warm microwave rice; top with crispy onions. "
    "Tangy, crunchy, ~38g protein, 4 minutes."
)
MAX_CHARS = 180


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= MAX_CHARS, (
        f"entry is {len(ENTRY)} characters, limit is {MAX_CHARS}"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"entry.txt written: {len(ENTRY)} characters (limit {MAX_CHARS})")


if __name__ == "__main__":
    main()
