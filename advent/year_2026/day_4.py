from advent.runner import register
from collections import defaultdict
import itertools

class InvalidLength(Exception):
    pass

@register(4, 2026, 1, True)
def barcodes_1(text):
    total_length = 0
    for line in text:
        found_sublength = False
        for length in range(1, len(line)):
            try:
                for char_index in range(length):
                    seen_letter = None
                    i = char_index
                    while i < len(line):
                        if line[i] != "?":
                            if seen_letter is None:
                                seen_letter = line[i]
                            elif line[i] != seen_letter:
                                raise InvalidLength
                        i += length              
                total_length += length
                found_sublength = True
                break
            except InvalidLength:
                pass
        if not found_sublength:
            total_length += len(line)

    return total_length

@register(4, 2026, 2, True)
def barcodes_1(text):
    line = ""
    for l in text:
        line += l

    for length in range(1, len(line)):
        try:
            for char_index in range(length):
                seen_letter = None
                i = char_index
                while i < len(line):
                    if line[i] != "?":
                        if seen_letter is None:
                            seen_letter = line[i]
                        elif line[i] != seen_letter:
                            raise InvalidLength
                    i += length              
            return length
        except InvalidLength:
            pass
        
    return len(line)