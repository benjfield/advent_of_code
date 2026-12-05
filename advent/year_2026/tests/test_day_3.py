from advent.year_2026.day_3 import *

def test_ids_1_1():
    data = '''#...#
.....
.....
.....
#...#'''.split("\n")

    assert squares_1(data) == 1

def test_ids_1_2():
    data = '''.#..#
.....
.....
.#..#
.....'''.split("\n")

    assert squares_1(data) == 1

def test_ids_1_3():
    data = '''.....
.....
.##..
.##..
.....'''.split("\n")

    assert squares_1(data) == 1

def test_ids_1_4():
    data = '''#.###
.##.#
##.##
.#.#.
.##.#'''.split("\n")

    assert squares_1(data) == 1

    
def test_ids_2_1():
    data = '''#...#
.....
.....
.....
#...#'''.split("\n")

    assert squares_2(data) == 1
    
def test_ids_2_2():
    data = '''.#...
....#
.....
#....
...#.'''.split("\n")
    
    assert squares_2(data) == 1
    
def test_ids_2_3():
    data = '''..#..
.....
#...#
.....
..#..'''.split("\n")
        
    assert squares_2(data) == 1
                