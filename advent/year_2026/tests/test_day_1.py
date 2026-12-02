from advent.year_2026.day_1 import *

text = '''57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76'''.split("\n")

def test_ids_1():
    assert ids_1(text) == 186276

def test_ids_2():
    assert ids_2(text) == 193050