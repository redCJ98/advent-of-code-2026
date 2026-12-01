"""Advent of Code - Day 1: Dusty Shed.

Part 1: multiply the three IDs that appear most often.
Part 2: multiply the three IDs that appear least often.

Usage:
    python3 solution.py [input_file]
"""

import math
import sys
from collections import Counter

DEFAULT_INPUT = "input.txt"
TOP_N = 3


def read_ids(filename: str) -> list[int]:
    """Read one integer ID per line, ignoring blank lines."""
    with open(filename) as f:
        return [int(line) for line in f if line.strip()]


def most_common_ids(counts: Counter,
                    n: int = TOP_N) -> list[int]:
    """Return the n IDs that appear the most often."""
    return [id_ for id_, _ in counts.most_common(n)]


def least_common_ids(counts: Counter,
                     n: int = TOP_N) -> list[int]:
    """Return the n IDs that appear the least often."""
    return [id_ for id_, _ in counts.most_common()[-n:]]


def has_tie_at_cutoff(counts: Counter,
                      n: int = TOP_N,
                      least: bool = False) -> bool:
    """Check whether the n-th and (n+1)-th IDs share the same frequency.

    If they do, the puzzle answer would be ambiguous.
    """
    frequencies = sorted(counts.values(), reverse=not least)
    return len(frequencies) > n and frequencies[n - 1] == frequencies[n]


def main() -> None:
    filename = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_INPUT

    try:
        ids = read_ids(filename)
    except FileNotFoundError:
        sys.exit(f"Error: file '{filename}' not found.")
    except PermissionError:
        sys.exit(f"Error: no permission to read '{filename}'.")
    except ValueError as error:
        sys.exit(f"Error: '{filename}' contains a non-integer line ({error}).")

    counts = Counter(ids)

    print(f"Top 5 most frequent:  {counts.most_common(5)}")
    print(f"Top 5 least frequent: {counts.most_common()[-5:]}")

    if has_tie_at_cutoff(counts):
        print("Warning: tie at the cutoff for Part 1,"
              " result may be ambiguous.")
    if has_tie_at_cutoff(counts, least=True):
        print("Warning: tie at the cutoff for Part 2,"
              " result may be ambiguous.")

    part1 = math.prod(most_common_ids(counts))
    part2 = math.prod(least_common_ids(counts))

    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")


if __name__ == "__main__":
    main()
