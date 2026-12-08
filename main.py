#!/usr/bin/env python3
"""One sentence that makes a stranger smile.

Writes a single warm, witty sentence (<=280 characters) to entry.txt.
The sentence offers shelter to a stranger in the rain: hyper-specific
detail (214 days, 8:47 on a Tuesday) with a small twist in the final
clause, so it lands as genuine warmth first and a joke second.
"""

import os

SENTENCE = (
    "I have carried this spare umbrella for 214 days waiting for a stranger "
    "to need it, and you, getting soaked at 8:47 on a Tuesday, are the first "
    "one who smiled instead of calling security."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
