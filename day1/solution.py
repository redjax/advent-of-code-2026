"""https://adventofcode.com/2026/day/1

Problem:

  Part1:
  Analyze your list of IDs. What do you get if you multiply together the three IDs which appear most often?

  Part2:
  Analyze your list of IDs again. What do you get if you multiply together the three IDs which appear least often?
"""

from pathlib import Path
from collections import Counter
from math import prod

script_dir = Path(__file__).resolve().parent
inputs_file = script_dir / "inputs.txt"

if not inputs_file.exists():
    raise FileNotFoundError(f"Could not find inputs file at path: {inputs_file}")


## Read inputs from file into list
with open(inputs_file, "r") as f:
    inputs: list[int] = [int(line.strip()) for line in f if line.strip()]

print(f"Loaded {len(inputs)} input(s)")

## Count occurrences of each unique value
counts = Counter(inputs)

## Find top 3 most occurring numbers
top_3: list[tuple[int, int]] = counts.most_common(3)
## Find bottom 3 least occurring numbers
bottom_3: list[tuple[int, int]] = counts.most_common()[-4:-1]

print(f"Top 3 most occurring: {top_3}")
print(f"Bottom 3 least occurring: {bottom_3}")

## Find product of top & bottom 3 numbers
total_top = prod(number for number, count in top_3)
total_bottom = prod(number for number, count in bottom_3)

print(f"Solution part 1: {total_top}")
print(f"Solution part 2: {total_bottom}")

