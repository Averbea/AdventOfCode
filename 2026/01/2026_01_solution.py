""" Advent of code Year 2026 Day 1 solution
Link to task: https://adventofcode.com/2026/day/1
Author = Averbea
Date = 02/12/2026
"""


from utils.templateutils import timeit, read_input_file
from functools import reduce

def process_input(input_data: str):
    """parses the input file and returns the result"""
    input_data = input_data.strip().splitlines()
    return input_data


def get_counts(lines: list[str]):
    counts = {}
    for line in lines:
        if(line not in counts):
            counts[line] = 1
        else:
            counts[line] += 1
    sorted_counts = sorted(counts.items(), key=lambda x: x[1])
    return sorted_counts

@timeit
def part_one(input_data: str):
    """Solution for Part 1"""
    data = process_input(input_data)
    sorted_counts = get_counts(data)
    most_three = [int(x[0]) for x in sorted_counts[-3:]]
    return reduce(lambda x, y: x * y, most_three)


@timeit
def part_two(input_data: str):
    """Solution for Part 2"""
    data = process_input(input_data)
    sorted_counts = get_counts(data)
    least_three = [int(x[0]) for x in sorted_counts[:3]]
    return reduce(lambda x, y: x * y, least_three)


if __name__ == "__main__":
    file_content = read_input_file(test=False)
    print("Part One : " + str(part_one(file_content)) + "\n")
    print("Part Two : " + str(part_two(file_content)))

