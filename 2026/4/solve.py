#!/usr/bin/env python3

# =============================================
#  Maciej Garbacz | garbaczdev@gmail.com
#  Advent of Code solutions
#  https://github.com/garbaczdev/adventofcode
# =============================================

from sys import argv
from datetime import datetime


def has_colission(barcode: str, size: int) -> bool:
    """
    Having a barcode and the size of the modular clock, it "wraps" the
    barcode around the clock and returns whether 2 colors occupy the same slot.
    """
    color_for_idx = dict()

    for idx, color in enumerate(barcode):
        # Skip no colors
        if color == "?":
            continue

        # Put the idx on the number circle
        idx = idx % size

        if color_for_idx.get(idx) is None:
            # No colors for that index yet
            color_for_idx[idx] = color
        else:
            # There is a color for this index

            if color != color_for_idx[idx]:
                # There is another color for that index, thus it is a colission
                return True

    return False

def part1(_in):
    """
    Approach 1:
    Try out every combination of instructions. For each instructions, zip with 
    barcode and check. Return the smallest one.
    Time: O(6^n), Space: O(1)

    Approach 2:
    Treat it as a number theory problem. For each instruction set length, put
    the barcode colors on the modular clock of that size. If there are no colissions
    (more than 1 color for number cicle index), that means that there could be an
    instruction set that satisfies it.
    Time: O(n^2), Space: O(n)
    """
    total = 0

    for barcode in _in:
        for size in range(1, len(barcode) + 1):
            if not has_colission(barcode, size):
                total += size
                break

    return total

def part2(_in):
    """
    Reuse approach 2 from part 1. O(n^2) should handle it...
    """
    barcode = "".join(_in)

    for size in range(1, len(barcode) + 1):
        if not has_colission(barcode, size):
            return size

    return -1

def get_input(filename: str):
    with open(filename, "r") as f:
        _in = [
            line
            for line in f.read().split("\n")
            if line.split()
        ]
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
