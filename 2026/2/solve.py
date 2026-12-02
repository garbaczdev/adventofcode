#!/usr/bin/env python3

# =============================================
#  Maciej Garbacz | garbaczdev@gmail.com
#  Advent of Code solutions
#  https://github.com/garbaczdev/adventofcode
# =============================================

from sys import argv
from datetime import datetime

from collections import Counter


COLORS = "roygbv"
COLOR_TO_IDX = {
    color: idx
    for idx, color in enumerate(COLORS)
}


def part1(_in):
    """
    Approach 1:
    Treat each color as an index on a mod 6 circle.
    Time: O(n), Space: O(1)
    """
    distance = 0
    current_idx = 0

    for color in _in:
        color_idx = COLOR_TO_IDX[color]

        diff = color_idx - current_idx
        if diff <= 0:
            diff += len(COLORS)

        distance += diff
        current_idx = color_idx

    return distance

def part2(_in):
    """
    Approach 1:
    Perform counting sort. For each (color, count) add count*6 and move to the 
    furthest non-visited color.
    Time: O(n), Space: O(1)
    """

    # Get {color: count} dict
    count_for_color = {color: 0 for color in COLORS}
    for color in _in:
        count_for_color[color] += 1

    # Move until all colors are consumed
    distance = 0
    current_color = 'r'
    while any(count > 0 for count in count_for_color.values()):
        # Consume all for this color
        if count_for_color[current_color] > 0:
            distance += count_for_color[current_color] * 6
            count_for_color[current_color] = 0

        # Get the furthest non-0-count color
        current_idx = COLOR_TO_IDX[current_color]
        for offset in range(len(COLORS) - 1, 0, -1):

            next_idx = (current_idx + offset) % len(COLORS)
            next_color = COLORS[next_idx]

            if count_for_color[next_color] > 0:
                distance += offset
                count_for_color[next_color] -= 1
                current_color = next_color
                break

    return distance

def get_input(filename: str):
    with open(filename, "r") as f:
        _in = [
            line
            for line in f.read().split("\n")
            if line.split()
        ][0]
    return _in

def benchmark(name: str, func, *_in) -> None:
    """
    Utility function to benchmark the given part function, printing timing and result.

    Parameters:
        name (str): A label to print alongside the benchmark.
        func (callable): The function to call.
        *_in: Arguments to pass to the function.

    Returns:
        None
    """
    now = datetime.now()
    result = func(*_in)
    _time = datetime.now() - now
    print(f"({_time}) {name}: {result}")

def main() -> None:
    """
    Reads command-line argument for the input file name, processes both parts,
    and prints their results and timings.

    Returns:
        None
    """
    if len(argv) < 2:
        print("Provide the file name")
        return
    _in = get_input(argv[1])
    benchmark("PART 1", part1, _in)
    benchmark("PART 2", part2, _in)

if __name__ == "__main__":
    main()
