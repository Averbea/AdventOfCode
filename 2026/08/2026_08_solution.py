""" Advent of code Year 2026 Day 8 solution
Link to task: https://adventofcode.com/2026/day/8
Author = Averbea
Date = 09/12/2026
"""


from utils.templateutils import timeit, read_input_file


def process_input(input_data: str):
    """parses the input file and returns the result"""
    seed, start, length = [line.split(' ')[-1] for line in input_data.splitlines()]
    return seed, int(start), int(length)


@timeit
def part_one(input_data: str):
    """Solution for Part 1"""
    seed, start, length = process_input(input_data)

    string = seed
    i = 1

    while len(string) < start + length:
        to_add = string[i-1:i+i-1][::-1]
        string += to_add
        i += 1
    return string[start-1:start + length-1]


@timeit
def part_two(input_data: str):
    """Solution for Part 2"""
    seed, start, length = process_input(input_data)

    return 0


if __name__ == "__main__":
    file_content = read_input_file(test=False)
    print("Part One : " + str(part_one(file_content)) + "\n")
    print("Part Two : " + str(part_two(file_content)))

