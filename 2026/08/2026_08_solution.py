""" Advent of code Year 2026 Day 8 solution
Link to task: https://adventofcode.com/2026/day/8
Author = Averbea
Date = 09/12/2026
"""


from utils.templateutils import timeit, read_input_file
import re
from math import sqrt, floor, ceil, isqrt
from collections import Counter

def process_input(input_data: str):
    """parses the input file and returns the result"""
    seed, start, length = [line.split(' ')[-1] for line in input_data.splitlines()]
    return seed, int(start), int(length)


def find_step(idx, seed):
    # idx ist 1-basiert
    remaining = idx - len(seed)

    if remaining <= 0:
        return 0  # Im Seed

    discriminant = 1 + 8 * remaining
    step = (isqrt(discriminant) - 1) // 2

    if step * (step + 1) // 2 < remaining:
        step += 1

    return step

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





def find_letter_at(idx, seed):

    # chars_in_chunk_X = len(seed) + 1 + 2 + 3 + 4 + ... + X
    #                 = len(seed) + x * (x+1) / 2

    # ==>            x^2 +x - 2* (chars_in_step_X  - len(seed)) = 0
    # ==> (pq-Formel)  x = - 1/2 +- sqrt((1/2)**2 - (- 2* (chars_in_step_X  - len(seed)) )
    #                    = - 1/2 +- sqrt(1/4  + 2*(chars_in_step_X - len(seed)))


    # step is equal to block we are in 
    while idx > len(seed):


        block = ceil(-0.5 + sqrt(0.25 + 2*(idx - len(seed))))
        end_of_cur_block = block * (block + 1) // 2
        idx_from_back_of_cur_block = end_of_cur_block - (idx - len(seed))
        copy_start = block

        idx_in_previous_block = copy_start + idx_from_back_of_cur_block # as the string is reversed
        idx = idx_in_previous_block

    return seed[idx-1] # idx is 1 based


@timeit
def part_two(input_data: str):
    """Solution for Part 2"""
    seed, start, length = process_input(input_data)
    start += 100000000000000
    return ''.join(find_letter_at(idx, seed) for idx in range(start, start + length))


if __name__ == "__main__":
    file_content = read_input_file(test=False)
    print("Part One : " + str(part_one(file_content)) + "\n")
    print("Part Two : " + str(part_two(file_content)))

