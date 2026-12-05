""" Advent of code Year 2026 Day 4 solution
Link to task: https://adventofcode.com/2026/day/4
Author = Averbea
Date = 05/12/2026
"""


from utils.templateutils import timeit, read_input_file
from functools import cache
from collections import defaultdict

def process_input(input_data: str):
    """parses the input file and returns the result"""
    return input_data.splitlines()


@cache
def barcodes_match(b: str, pattern: str) -> bool:

    for i,c in enumerate(b):
        c_pattern = pattern[i % len(pattern)]
        if c == '?':
            continue
        if c_pattern != c:
            return False
    return True

def find_match(barcode: str):
    colors = 'roybgv'
    for i in range(1, len(barcode)+1):
        prefix =  barcode[:i]
        #placeholders = [i for i, char in enumerate(text) if char == "?"]

        options = {''}
        for p in prefix:
            if p == '?':
                options = {o[:i] + c for o in options for c in colors}
            else:
                options = {o[:i] + p for o in options}

        for o in options:
            
            if barcodes_match(barcode, o):
                return i

@timeit
def part_one(input_data: str):
    """Solution for Part 1"""
    barcodes = process_input(input_data)
    instructions_needed = 0
    for barcode in barcodes:
        instructions_needed += find_match(barcode)
    return instructions_needed


def can_fit_in_pattern_length(l: int, positions:dict):
    positions_in_pattern = defaultdict(set)

    for color, values in positions.items():
        positions_in_pattern[color] = set(map(lambda x: x % l, values))

    occupied_positions = set()
    for color, values in positions_in_pattern.items():
        for v in values:
            if v > l:
                return False
            if v in occupied_positions: 
                return False
            occupied_positions.add(v)
    return True

@timeit
def part_two(input_data: str):
    """Solution for Part 2"""
    barcode = process_input(input_data)
    barcode = ''.join(barcode)
    positions = defaultdict(set)
    for i, c in enumerate(barcode):
        if c in 'roybgv':
            positions[c].add(i)
    plength = 1
    while True:
        if can_fit_in_pattern_length(plength, positions):
            return plength                    
        plength += 1


if __name__ == "__main__":
    file_content = read_input_file(test=False)
    print("Part One : " + str(part_one(file_content)) + "\n")
    print("Part Two : " + str(part_two(file_content)))

