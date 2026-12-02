""" Advent of code Year 2026 Day 2 solution
Link to task: https://adventofcode.com/2026/day/2
Author = Averbea
Date = 02/12/2026
"""


from utils.templateutils import timeit, read_input_file
from collections import Counter
def process_input(input_data: str):
    """parses the input file and returns the result"""
    # TODO parse input into correct data structure
    return input_data


def find_distance(last_waypoint, next_waypoint):
    pattern = 'roygbv'
    idx_last = pattern.find(last_waypoint)
    idx_next = pattern.find(next_waypoint)
    distance = idx_next - idx_last
    if idx_next <= idx_last: 
        distance += len(pattern)
    return distance


@timeit
def part_one(input_data: str):
    """Solution for Part 1"""
    instructions = process_input(input_data)
    travelled = 0

    start_waypoint = 'r'

    last_waypoint = start_waypoint
    for instruction in instructions:
        distance = find_distance(last_waypoint, instruction)
        travelled += distance
        last_waypoint = instruction

    return travelled


@timeit
def part_two(input_data: str):
    """Solution for Part 2"""
    instructions = process_input(input_data)

    counts = Counter(instructions)

    order = 'rvbgyo' # pattern in reverse, start from red
    travelled = 0

    start_waypoint = 'r'
    last_waypoint = start_waypoint
    for o in order: 
        times = counts.get(o) or 0
        
        distance = 0
        if times > 0:
            distance += find_distance(last_waypoint, o)
            last_waypoint = o
        if times > 1:
            distance += (len(order) * (times -1))
        travelled += distance
    
    return travelled


if __name__ == "__main__":
    file_content = read_input_file(test=False)
    print("Part One : " + str(part_one(file_content)) + "\n")
    print("Part Two : " + str(part_two(file_content)))

