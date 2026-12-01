# Advent of Code - Day 1: Dusty Shed

## Problem summary

The input is a list of integer IDs, one per line. Each ID labels a type of item.

- **Part 1:** find the three IDs that appear **most** often and multiply them.
- **Part 2:** find the three IDs that appear **least** often and multiply them.

Example (from the puzzle statement):

| ID | Occurrences |
|----|-------------|
| 57 | 6           |
| 43 | 5           |
| 76 | 4           |
| 78 | 3           |
| 45 | 2           |
| 55 | 1           |

- Part 1: `57 * 43 * 76 = 186276`
- Part 2: `45 * 78 * 55 = 193050`

## Approach

This is a classic **frequency counting** problem.

1. Read the file, converting each non-empty line to an `int`.
2. Count occurrences of each ID with `collections.Counter`.
3. Use `Counter.most_common()`, which returns `(id, count)` pairs sorted by count in descending order:
   - Part 1: take the first three, `most_common(3)`.
   - Part 2: take the last three, `most_common()[-3:]`. `Counter` has no `least_common`, but the full sorted list makes this a simple slice.
4. Keep only the IDs (not the counts) and multiply them with `math.prod`.

## Things to watch out for

- **IDs are labels, not quantities.** Only how often each one appears matters.
- **Blank lines:** filtered out while reading, so a trailing newline does not crash `int()`.
- **Ties at the cutoff:** if the 3rd and 4th IDs share the same count, the answer is ambiguous because the puzzle does not define a tie-breaker. The script checks this and prints a warning. It is especially relevant for Part 2, where low counts like 1 or 2 are very likely to be shared by many IDs.
- **Input errors:** reading the file is wrapped in a `try`/`except` block that handles a missing file (`FileNotFoundError`), unreadable file (`PermissionError`) and lines that are not integers (`ValueError`). Instead of a long traceback, the script exits with a short, readable message. `sys.exit("message")` prints to stderr and returns a non-zero exit code.
- **Naming:** the loop variable is `id_` instead of `id` to avoid shadowing the Python built-in.

## Complexity

- Time: `O(n)` to count, plus `O(k log k)` to sort the `k` distinct IDs inside `most_common()`.
- Space: `O(k)` for the counter.

## Usage

```bash
python solution.py            # reads input.txt
python solution.py my_file    # reads a custom file
```

Requires Python 3.9+ (uses `list[int]` type hints).

## Possible improvements

- Use `heapq.nlargest` / `heapq.nsmallest` to avoid sorting every distinct ID (`O(k log 3)` instead of `O(k log k)`). Overkill for this input size, but a good practice.
- Add unit tests using the example from the puzzle statement.
