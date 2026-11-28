import argparse
import sys
from dataclasses import dataclass


@dataclass
class Counts:
    lines: int = 0
    words: int = 0
    chars: int = 0
    bytes: int = 0


def count_lines(data: bytes) -> int:
    """Number of newline characters."""
    return data.count(b"\n")


def count_words(data: bytes) -> int:
    """Number of runs of non-whitespace."""
    return len(data.split())


def count_bytes(data: bytes) -> int:
    """Length in bytes."""
    return len(data)


def count_chars(data: bytes) -> int:
    """Length in characters after decoding UTF-8 (for -m)."""
    return len(data.decode("utf-8", errors="replace"))


def count_all(data: bytes) -> Counts:
    """Run all four counters and return a Counts."""
    return Counts(
        lines=count_lines(data),
        words=count_words(data),
        chars=count_chars(data),
        bytes=count_bytes(data),
    )


def read_input(path: str) -> bytes:
    """Read a file in binary mode, or stdin if path is '-'."""


def parse_args(argv: list[str]) -> argparse.Namespace:
    """Define -l, -w, -c, -m and a 'files' list (default ['-'])."""


def format_row(
    counts: Counts, args: argparse.Namespace, name: str | None, width: int
) -> str:
    """One output line: the selected counts in wc's order, right-aligned, then the name."""


def main(argv: list[str] | None = None) -> int:
    """Parse args, count each file, print rows and a total, return the exit code."""


if __name__ == "__main__":
    sys.exit(main())
