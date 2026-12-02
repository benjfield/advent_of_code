from advent.runner import register
from collections import defaultdict
import itertools

@register(1, 2026, 1, True)
def ids_1(text):
    counts = {}

    for id in text:
        count = counts.get(id, 0)
        counts[id] = count + 1

    sorted_counts = sorted(counts.values())

    answer = 1
    for k, v in counts.items():
        if v >= sorted_counts[-3]:
            answer *= int(k)

    return answer

@register(1, 2026, 2, True)
def ids_2(text):
    counts = {}

    for id in text:
        count = counts.get(id, 0)
        counts[id] = count + 1

    sorted_counts = sorted(counts.values())

    answer = 1
    for k, v in counts.items():
        if v <= sorted_counts[2]:
            answer *= int(k)

    return answer