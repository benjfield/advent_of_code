from advent.runner import register
from collections import defaultdict
import itertools

@register(3, 2026, 1, True)
def squares_1(text):
    grid = []

    for line in text:
        grid.append([x == "#" for x in line])

    squares = 0

    for y, line in enumerate(grid):
        for x, is_tree in enumerate(line):
            if is_tree:
                for distance in range(1, len(line) - x):
                    if (x + distance < len(line) and y + distance < len(grid)):
                        if grid[y][x + distance] and grid[y + distance][x] and grid[y + distance][x + distance]:
                            squares += 1

    return squares

@register(3, 2026, 2, True)
def squares_2(text):
    grid = []

    for line in text:
        grid.append([x == "#" for x in line])

    squares = 0

    for y, line in enumerate(grid):
        for x, is_tree in enumerate(line):
            if is_tree:
                for distance in range(1, len(line) - x + len(grid) - y):
                    for x_distance in range(1, distance + 1):
                        y_distance = distance - x_distance

                        x_1 = x + x_distance
                        y_1 = y + y_distance

                        x_2 = x + x_distance - y_distance
                        y_2 = y + distance

                        x_3 = x - y_distance
                        y_3 = y + x_distance

                        if max(x_1, x_2, x_3) < len(line) and x_3 >= 0 and y_2 < len(grid):
                            if grid[y_1][x_1] and grid[y_2][x_2] and grid[y_3][x_3]:
                                squares += 1

    return squares