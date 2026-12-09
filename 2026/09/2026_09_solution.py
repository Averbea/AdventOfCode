""" Advent of code Year 2026 Day 9 solution
Link to task: https://adventofcode.com/2026/day/9
Author = Averbea
Date = 09/12/2026
"""


from utils.templateutils import timeit, read_input_file


def process_input(input_data: str) -> dict:
    """parses the input file and returns the result"""
    tiles = dict()
    for y, line in enumerate(input_data.splitlines()):
        for x, tile in enumerate(line):
            tiles[(x,y)] = tile
    return tiles



def above(coord):
    return (coord[0], coord[1]-1)

def below(coord):
    return (coord[0], coord[1]+1)

def left(coord):
    return (coord[0]-1, coord[1])

def right(coord):
    return (coord[0]+1, coord[1])

def above_obstructed(coord, tiles):
    return get_tile_at(above(coord), tiles) in "#-LJ"

def below_obstructed(coord, tiles):
    return get_tile_at(below(coord), tiles) in "#-F7"

def left_obstructed(coord, tiles):
    return get_tile_at(left(coord), tiles) in "#|7J"

def right_obstructed(coord, tiles):
    return get_tile_at(right(coord), tiles) in "#|FL"


def can_connect_right(coord, tiles):
    return get_tile_at(right(coord), tiles) in "-J7"

def can_connect_left(coord, tiles):
    return get_tile_at(left(coord), tiles) in "-LF"

def can_connect_above(coord, tiles):
    return get_tile_at(above(coord), tiles) in "|7F"

def can_connect_below(coord, tiles):
    return get_tile_at(below(coord), tiles) in "|JL"


def get_tile_at(coord, tiles: dict):
    return tiles.get(coord, '#')


def time_to_print(tiles:dict):

    lookup = {
        '.': 0,
        '#': 0,
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13
    }
    time = 0

    for k,v in tiles.items():
        time += lookup[v] * (1 + 1000 * k[0] + k[1])
    return time

def print_mainboard(tiles):
    max_x = max(map(lambda c: c[0], tiles.keys()))
    max_y = max(map(lambda c: c[1], tiles.keys()))

    for y in range(max_y+1):
        line = ""
        for x in range(max_x+1):
            line += tiles[(x,y)]
        print(line)


def fill_obvious_tiles(tiles):
    damaged_coords = set(coord for coord, tile in tiles.items() if tile == '.')

    lookup = [
        ([above_obstructed, below_obstructed], '-'),
        ([left_obstructed, right_obstructed], '|'),
        ([left_obstructed, above_obstructed], 'F'),
        ([above_obstructed, right_obstructed], '7'),
        ([left_obstructed, below_obstructed], 'L'),
        ([below_obstructed, right_obstructed], 'J'),
        ([can_connect_above, can_connect_below], '|'),
        ([can_connect_left, can_connect_right], '-'),
        ([can_connect_above, can_connect_left], 'J'),
        ([can_connect_above, can_connect_right], 'L'),
        ([can_connect_below, can_connect_left], '7'),
        ([can_connect_below, can_connect_right], 'F'),
    ]
    while True:
        found_new = set()
        for coord in damaged_coords:
            for conditions, to_set in lookup:
                if all(c(coord, tiles) for c in conditions):
                    tiles[coord] = to_set
                    found_new.add(coord)
                    break
        if not found_new:
            break
        damaged_coords.difference_update(found_new)
    


@timeit
def part_one(input_data: str):
    """Solution for Part 1"""
    tiles = process_input(input_data)
    fill_obvious_tiles(tiles)
    
    return time_to_print(tiles)


@timeit
def part_two(input_data: str):
    """Solution for Part 2"""
    tiles = process_input(input_data)
    fill_obvious_tiles(tiles)

    
    return 0


if __name__ == "__main__":
    file_content = read_input_file(test=False)
    print("Part One : " + str(part_one(file_content)) + "\n")
    print("Part Two : " + str(part_two(file_content)))

