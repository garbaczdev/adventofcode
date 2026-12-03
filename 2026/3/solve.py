#!/usr/bin/env python3

# =============================================
#  Maciej Garbacz | garbaczdev@gmail.com
#  Advent of Code solutions
#  https://github.com/garbaczdev/adventofcode
# =============================================

from sys import argv
from datetime import datetime


def part1(_in):
    """
    Approach 1:
    For every pair (point A, point B), where
        A.x < B.x and A.y < B.y and (B.y - A.y == B.x - A.x)
        (that form a square, where A is top-left corner)
    Check whether every square corner is "#".
    Time: O(n*m*n*m), Space: O(1)


    Approach 2:
    For every point A, treat it as top-left corner of the square,
    and progressively grow it. Check every resulting square
    Time: O(n*m*(n+m)), Space: O(1)
    """
    height = len(_in)
    width = len(_in[0])

    square_count = 0

    for y in range(height):
        for x in range(width):

            # Skip the empty spaces as there won't be a square here
            if _in[y][x] == ".":
                continue

            size = 1
            while x + size < width and y + size < height:
                # Check if this is a valid square
                if _in[y][x + size] == "#" \
                and _in[y + size][x] == "#" \
                and _in[y + size][x + size] == "#":
                    square_count += 1

                size += 1

    return square_count

def part2(_in):
    """
    Approach 1:
    For every 4 points (ensure no overlap by applying an upper-triangular
    O(n^4) for-loop) calculate distances to each of the other points and ensure 
    that there is a circular path through them where each edge has the same distance.
    If it does, check whether each point has a # there.
    Time: O((n*m)^4), Space: O(1)

    Approach 2:
    At every point A, find every point B that could create a side of the square,
    which is rotated by 90 degrees clockwise. Then, build the rest of the square
    and check each corner.
    Time: O((n*m)^2), Space: O(1)
    """

    height = len(_in)
    width = len(_in[0])

    square_count = 0

    # Returns whether a x, y coordinate pair is a valid square corner
    is_valid_corner = lambda x, y: x < width \
        and x >= 0 \
        and y < height \
        and y >= 0 \
        and _in[y][x] == "#"

    for y in range(height):
        for x in range(width):
            # Skip the empty spaces as there won't be a square here
            if _in[y][x] == ".":
                continue

            # Check every possible square that could be rotated by up to 90 deg clockwise
            for x_n in range(x + 1, width):
                for y_n in range(y, height):

                    # Check whether top-right corner is valid
                    if not is_valid_corner(x_n, y_n):
                        continue

                    x_d = x_n - x
                    y_d = y_n - y

                    # Check bottom left and bottom right
                    if not is_valid_corner(x - y_d, y + x_d) \
                    or not is_valid_corner(x_n - y_d, y_n + x_d):
                        continue

                    # All corners form a valid square and have # at their cords
                    square_count += 1

    return square_count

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
