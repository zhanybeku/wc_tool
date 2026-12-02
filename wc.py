#!/usr/bin/env python3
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
    if path == "-":
        return sys.stdin.buffer.read()
    with open(path, "rb") as f:
        return f.read()


def parse_args(argv: list[str]) -> argparse.Namespace:
    """Define -l, -w, -c, -m and a 'files' list (default ['-'])."""
    parser = argparse.ArgumentParser(prog="ccwc")
    parser.add_argument("-l", action="store_true", help="count lines")
    parser.add_argument("-w", action="store_true", help="count words")
    parser.add_argument("-c", action="store_true", help="count bytes")
    parser.add_argument("-m", action="store_true", help="count characters")
    parser.add_argument("files", nargs="*", default=["-"])
    return parser.parse_args(argv)


def format_row(
    counts: Counts, args: argparse.Namespace, name: str | None, width: int
) -> str:
    """One output line: the selected counts in wc's order, right-aligned, then the name."""
    selected = []
    if args.l:
        selected.append(counts.lines)
    if args.w:
        selected.append(counts.words)
    if args.m:
        selected.append(counts.chars)
    if args.c:
        selected.append(counts.bytes)

    line = "".join(f"{n:{width}}" for n in selected)
    if name:
        line += f" {name}"
    return line


def main(argv: list[str] | None = None) -> int:
    """Parse args, count each file, print rows and a total, return the exit code."""
    args = parse_args(argv)

    if not (args.l or args.w or args.c or args.m):
        args.l = args.w = args.c = True

    for path in args.files:
        data = read_input(path)
        counts = count_all(data)
        name = None if path == "-" else path
        print(format_row(counts, args, name, 8))

    return 0


if __name__ == "__main__":
    sys.exit(main())
