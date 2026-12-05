""" Advent of code Year 2026 Day 5 solution
Link to task: https://adventofcode.com/2026/day/5
Author = Averbea
Date = 05/12/2026
"""

from enum import Enum
from functools import cache

class ButtonType(Enum):
    NORMAL = 1
    MULTIPLY = 2
    DIVIDE = 3
    REPLACE = 4
    OCTAL = 5
    BACKSPACE = 6

from utils.templateutils import timeit, read_input_file


def process_input(input_data: str):
    """parses the input file and returns the result"""

    buttons = set()
    for b in input_data.split(' '):
        b = b[1:-1]
        if b == 'oct':
            buttons.add((ButtonType.OCTAL, ()))
        elif b == 'bksp':
            buttons.add((ButtonType.BACKSPACE, ()))
        elif b[0] == '*':
            buttons.add((ButtonType.MULTIPLY, int(b[1:])))
        elif b[0] == '/':
            buttons.add((ButtonType.DIVIDE, int(b[1:])))
        elif '->' in b:
            pos = b.find('->')
            buttons.add((ButtonType.REPLACE, (int(b[:pos]), int(b[pos+2:]))))
        else:
            buttons.add((ButtonType.NORMAL, (int(b))))
        

    return buttons


@cache
def execute(current: int, button):
    btn_type, args = button
    match btn_type:
        case ButtonType.NORMAL:
            return current * 10 + args
        case ButtonType.DIVIDE:
            return current // args
        case ButtonType.MULTIPLY:
            return current * args
        case ButtonType.REPLACE:
            return int(str(current).replace(str(args[0]), str(args[1])))
        case ButtonType.BACKSPACE:
            return current // 10
        case ButtonType.OCTAL:
            return int(str(oct(current)[2:]))



@timeit
def part_one(input_data: str):
    """Solution for Part 1"""
    numbers = set()

    buttons = process_input(input_data)
    for i1, b1 in enumerate(buttons):
        for i2, b2 in enumerate(buttons):
            for i3, b3 in enumerate(buttons):
                result = 0
                numbers.add(result)
                result = execute(result, b1)
                numbers.add(result)
                result = execute(result, b2)
                numbers.add(result)
                result = execute(result, b3)
                numbers.add(result)

    return sum(numbers)


@timeit
def part_two(input_data: str):
    """Solution for Part 2"""
    buttons = process_input(input_data)
    numbers = {0}
    while True:
        new_numbers = set()
        for n in numbers:
            for b in buttons:
                result = execute(n, b)
                if result >= 10000:
                    continue
                if result not in numbers:
                    new_numbers.add(result)

        if len(new_numbers) == 0:
            return sum(numbers)
        else: 
            numbers |= new_numbers
            

if __name__ == "__main__":
    file_content = read_input_file(test=False)
    print("Part One : " + str(part_one(file_content)) + "\n")
    print("Part Two : " + str(part_two(file_content)))

