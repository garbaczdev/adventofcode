#!/usr/bin/env python3

# =============================================
#  Maciej Garbacz | garbaczdev@gmail.com
#  Advent of Code solutions
#  https://github.com/garbaczdev/adventofcode
# =============================================

from sys import argv
from datetime import datetime

from typing import List
from collections import Counter
from math import prod
import heapq


def part1(_in):
    """
    Approach 1:
    Get the count for each number, sort by count to get the 3 most common numbers.
    Then multiply those numbers.
    Time: O(nlogn), Space: O(n)

    Approach 2:
    Instead of sorting, iterate dict 3 times to find max non-taken counts.
    Time: O(n), Space: O(n)

    Approach 3:
    We can iterate the pairs once and maintain a min-heap of 3 elements.
    Time: O(n), Space: O(n)
    """
    # For each number, there is a pair (num, count)
    num_count_pairs = list(Counter(_in).items())

    # Maintain 3 largest counts with a min-heap.
    # Count of elements is the heap key, while the number is the attached metadata.
    heap = []

    # First push 3 pairs onto the heap
    for idx in range(3):
        heapq.heappush(heap, (num_count_pairs[idx][1], num_count_pairs[idx][0])) 

    # Maintain a 3-element min heap
    for idx in range(3, len(num_count_pairs)):
        min_count = heap[0][0]
        num, count = num_count_pairs[idx]
        if count > min_count:
            heapq.heappop(heap)
            heapq.heappush(heap, (count, num))

    # Multiple the 3 most-common numbers
    return prod(num for count, num in heap)

def part2(_in):
    """
    We re-use approach 3 from part 1, but use a max heap instead!
    """
    # For each number, there is a pair (num, count)
    num_count_pairs = list(Counter(_in).items())

    # Maintain 3 smallest counts with a max-heap.
    # Count of elements is the heap key, while the number is the attached metadata.
    heap = []

    # First push 3 pairs onto the heap (use negative numbers as heapq only has a max-heap)
    for idx in range(3):
        heapq.heappush(heap, (-num_count_pairs[idx][1], num_count_pairs[idx][0])) 

    # Maintain a 3-element max heap
    for idx in range(3, len(num_count_pairs)):
        max_count = -heap[0][0]
        num, count = num_count_pairs[idx]

        if count < max_count:
            heapq.heappop(heap)
            heapq.heappush(heap, (-count, num))

    # Multiple the 3 most-common numbers
    return prod(num for count, num in heap)

def get_input(filename: str):
    with open(filename, "r") as f:
        _in = [
            int(line)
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
