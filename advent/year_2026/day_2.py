from advent.runner import register
from collections import defaultdict
import itertools

values = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}

@register(2, 2026, 1, False)
def waypoints_1(text):
    current_position = 0
    distance = 0

    for waypoint in text:
        if values[waypoint] > current_position:
            distance += values[waypoint] - current_position
        else:
            distance += 6 - current_position + values[waypoint]

        current_position = values[waypoint]

    return distance

@register(2, 2026, 2, False)
def waypoints_2(text):
    counts = {}
    for waypoint in text:
        count = counts.get(waypoint, 0)
        counts[waypoint] = count + 1

    distance = 0
    current_position = 0
    for key in ["v", "b", "g", "y", "o"]:
        if key in counts:
            if values[key] > current_position:
                distance += values[key] - current_position
            else:
                distance += 6 - current_position + values[key]

            current_position = values[key]

            counts[key] -= 1

    distance += 6 * sum(counts.values())

    return distance