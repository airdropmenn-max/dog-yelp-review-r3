"""A Dog's One-Line Yelp Review — make.fun entry (R3).

Writes one short Yelp review, written by a dog about the fire
hydrant, to /output/entry.txt. Standard library only, no network,
no input files: the review is a fixed string, so every run produces
byte-identical output. The punchline is a double meaning: the dog
"leaves a review" on the hydrant the way dogs leave reviews.
"""

import os
from pathlib import Path

REVIEW = (
    "The fire hydrant smells like a hundred dogs, never moves, "
    "and always has room for one more. Five stars \u2014 I left "
    "my review right on it."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the entry is exactly the review, 1-200 chars.
    output_path.write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
