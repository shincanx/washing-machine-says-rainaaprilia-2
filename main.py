"""Entry for make.fun's "The Funniest Thing Your Washing Machine Would Say".

Writes one funny first-person line from a washing machine to entry.txt
inside the output directory given by the MAKEFUN_OUTPUT_DIR environment
variable. Deterministic, stdlib only, no network, no randomness.
"""

import os
import sys

LINE = (
    "You set me to Delicates for a hoodie you wear to fix the sink. "
    "Delicates. I have seen what you do in that hoodie. "
    "There is nothing delicate about any of it."
)

MAX_CHARS = 280


def main() -> int:
    if len(LINE) > MAX_CHARS:
        print(f"line is {len(LINE)} chars, over the {MAX_CHARS} cap", file=sys.stderr)
        return 1
    if "\n" in LINE.strip():
        print("line must be a single line", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")

    print(f"wrote {len(LINE)}-character line to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
