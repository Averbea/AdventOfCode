""" Advent of code Year 2026 Day 6 solution
Link to task: https://adventofcode.com/2026/day/6
Author = Averbea
Date = 06/12/2026
"""


from collections import defaultdict, deque
from functools import cache
from utils.templateutils import timeit, read_input_file
from math import inf

def process_input(input_data: str):
    """parses the input file and returns the result"""
    lines = input_data.splitlines()
    result = []
    for line in lines:
        f, t = line.split('-')
        result.append((int(f), list(map(int, t.split(',')))))
    return result


def create_net(data):
    
    net = defaultdict(set)
    for f, t in data:
        for v in t:
            net[f].add(v)
            net[v].add(f)
    return net

@timeit
def part_one(input_data: str):
    """Solution for Part 1"""
    data = process_input(input_data)
    net = create_net(data)

    while len(net) > 9:
        to_remove = {k: v for k, v in net.items() if len(v) < 4}
        if len(to_remove) >= len(net): 
            break
        for k, vals in to_remove.items():
            for v in vals.copy(): 
                net[k].remove(v)
                
                if len(net[k]) == 0:
                    net.pop(k)
                net[v].remove(k)
                if len(net[v]) == 0:
                    net.pop(v)
                

    return list(filter(lambda i: len(i[1]) == 4,net.items()))[0][0]

def shortest_path(a: int, b: int, net: dict[int, list[int]]):
    if a == b:
        return 0
    visited = set()
    queue = deque([(a, 0)])
  
    while len(queue) > 0:
        cur, dist = queue.popleft()
        if cur == b: 
            return dist
        if cur in visited: 
            continue
        visited.add(cur)

        for n in net[cur]:
            queue.append((n, dist +1))





def all_points_within_manhattan_distance(p: tuple[int, int], dist: int) -> set[tuple[int, int]]:
    points = set()
    x, y = p
    for i in range(-dist, dist+1):
        y_dist = dist - abs(i)
        points.add((x + i, y +  y_dist ))
        points.add((x + i, y -  y_dist ))

    return points


def find_point(point_id:int, points: dict, net):
    points_with_distances = [
        (p[1], shortest_path(p[0], point_id, net)) for p in points.items()
    ]
    relevant_points = None
    for p, dist in points_with_distances :
        if dist == None: 
            continue
        candidates = all_points_within_manhattan_distance(p, dist)

        relevant_points = candidates if relevant_points is None else relevant_points & candidates    
        if len(relevant_points) == 1: 
            return relevant_points.pop()

    return None

@timeit
def part_two(input_data: str):
    """Solution for Part 2"""
    data = process_input(input_data)

    net = create_net(data)

    known = dict()
    known[1] = (47,30)
    known[2] = (29,59)
    known[3] = (56,35)
    
    for p in range(len(net)):
        new_point = find_point(p, known, net)
        if new_point: 
            known[p] = new_point

        point_of_2026 = find_point(2026, known, net)
        if point_of_2026 != None:
            print(p, "points were needed")
            return point_of_2026        

    


if __name__ == "__main__":
    file_content = read_input_file(test=False)
    print("Part One : " + str(part_one(file_content)) + "\n")
    print("Part Two : " + str(part_two(file_content)))

