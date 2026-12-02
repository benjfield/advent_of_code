from advent.year_2026.day_2 import *

def test_waypoints_1_1():
    assert waypoints_1("roygbv") == 11

def test_waypoints_1_2():
    assert waypoints_1("vbgyor") == 30

def test_waypoints_1_3():
    assert waypoints_1("vvvvvv") == 35

def test_waypoints_2_1():
    assert waypoints_2("vrvbvg") == 33

# def test_waypoints_2_2():
#     assert waypoints_1("groovyyoyo") == 55

# def test_waypoints_2_3():
#     assert waypoints_1("roygbvroygbvroygbv") == 103