"""A Dog's One-Line Yelp Review — make.fun entry (R3).

Writes one short Yelp review, written by a dog about the treat
jar, to /output/entry.txt. Standard library only, no network,
no input files: the review is a fixed string, so every run produces
byte-identical output. The punchline is the one star itself: the
treat jar only opens for hands, and the reviewer has paws.
"""

import os
from pathlib import Path

REVIEW = (
    "The treat jar smells like chicken, rattles like chicken, "
    "and only opens for hands. One star \u2014 I have paws."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the entry is exactly the review, 1-200 chars.
    output_path.write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
