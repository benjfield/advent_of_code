from advent.year_2026.day_5 import *

text = '''[9] [*9] [/2] [1->9] [oct] [bksp]'''

def test_buttons_1():
    assert buttons_1(text) == 4268

def test_buttons_2():
    assert buttons_2(text) == 35332647