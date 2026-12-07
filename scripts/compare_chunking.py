"""Compare chunk counts and character lengths."""

import argparse
import statistics
from pathlib import Path
import sys

sys.path.insert(
    0, str(Path(__file__).resolve().parent.parent)
)

from chunking import chunk_text


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "path",
        type=Path,
        help="UTF-8 text document",
    )

    args = parser.parse_args()

    data = args.path.read_text(encoding="utf-8")

    for size, overlap in (
        (500, 50),
        (1000, 150),
        (1500, 200),
    ):
        chunks = chunk_text(
            data,
            chunk_size=size,
            overlap=overlap,
        )

        avg = (
            statistics.mean(map(len, chunks))
            if chunks else 0
        )

        print(
            f"size={size} overlap={overlap} "
            f"chunks={len(chunks)} avg_chars={avg:.1f}"
        )

    print(
        "Chunk count comparison only: "
        "evaluate Hit@k before claiming quality improvement."
    )


if __name__ == "__main__":
    main()