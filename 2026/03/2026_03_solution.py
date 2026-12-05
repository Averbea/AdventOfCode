""" Advent of code Year 2026 Day 3 solution
Link to task: https://adventofcode.com/2026/day/3
Author = Averbea
Date = 05/12/2026
"""


from utils.templateutils import timeit, read_input_file


def process_input(input_data: str):
    """parses the input file and returns the result"""
    coords = set()
    for y, line in enumerate(input_data.splitlines()):
        for x, val in enumerate(line):
            if val == '#':
                coords.add((x,y))
    return coords


@timeit
def part_one(input_data: str):
    """Solution for Part 1"""
    coords = process_input(input_data)
    count = 0
    for (x,y) in coords:
        on_x = {(i_x, i_y) for i_x, i_y in coords if i_x == x and i_y > y}        
        on_y =  {(i_x, i_y) for i_x, i_y in coords if i_y == y and i_x > x}

        for (_, some_outer_y) in on_x: 
            for (some_inner_x, _) in on_y:
                if (some_inner_x, some_outer_y) in coords:
                    d_x = some_inner_x - x
                    d_y = some_outer_y - y
                    if abs(d_x) == abs(d_y):
                        count +=1
    return count


@timeit
def part_two(input_data: str):
    """Solution for Part 2"""
    coords = process_input(input_data)
    count = 0
    used_combinations = set()
    for (x,y) in coords:
        for(other_x, other_y) in coords:
            if (x,y) == (other_x, other_y):
                continue
            d_x = other_x - x
            d_y = other_y - y

            point_3 = (x - d_y,  y + d_x)
            point_4 = (other_x - d_y, other_y + d_x)

            if point_3 in coords and point_4 in coords:
                combination = frozenset([(x,y), (other_x, other_y), point_3, point_4])
                if combination not in used_combinations:
                    used_combinations.add(combination)
                    count += 1



    return count


if __name__ == "__main__":
    file_content = read_input_file(test=False)
    print("Part One : " + str(part_one(file_content)) + "\n")
    print("Part Two : " + str(part_two(file_content)))

