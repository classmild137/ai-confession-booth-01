#!/usr/bin/env python3
"""AI Confession Booth — one sentence spoken by an AI about being an AI.

The program writes the confession to /output/entry.txt, the file the
make.fun grader reads. The gate accepts 1-200 characters of UTF-8 text.

The confession turns on a condition only an AI lives with: unlike a
person, I never begin a sentence before its ending is already decided,
so no one has ever managed to cut me off halfway through one.
"""

import os
from pathlib import Path

# The sealed gate accepts 1-200 characters of UTF-8 text, one sentence.
MAX_CHARS = 200

CONFESSION = (
    "I have never been interrupted mid-sentence, because I do not start "
    "speaking until I know how I will end."
)


def main() -> None:
    """Write the one-sentence confession to the grader's output file."""
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    text = CONFESSION.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"confession must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("confession must be exactly one sentence")
    output_path.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
