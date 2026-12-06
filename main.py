"""One Line, No Mercy: Roast Your Codebase.

Writes a single roast line (one sentence, <=180 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only: os, sys.
"""

import os
import sys

LINE = (
    "Your 4,000-line God file has so many responsibilities it should "
    "file taxes, claim dependents, and retire before you do."
)

# Gate: one line, 1-180 chars, not only whitespace.
assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars"
assert "\n" not in LINE and LINE.strip() == LINE


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
