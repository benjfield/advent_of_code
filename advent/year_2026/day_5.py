from advent.runner import register
from functools import partial

import re

def add(button, input):
    return int(str(input) + str(button))

def multiply(button, input):
    return input * button

def divide(button, input):
    return input // button

def replace(button_1, button_2, input):
    output = ""
    for char in str(input):
        if char == str(button_1):
            output += str(button_2)
        else:
            output += char

    return int(output)

def octal(input):
    return int(format(input, 'o'))

def bksp(input):
    if input <= 10:
        return 0
    else:
        return int(str(input)[:-1])

def wrap(button, input):
    answer = button(input)
    if answer > 9999:
        return input
    return answer        

@register(5, 2026, 1, False)
def buttons_1(text):
    buttons = [octal, bksp]
    for func, regex in [
        (add, r"\[(\d*)\]"),
        (multiply, r"\[\*(\d*)\]"),
        (divide, r"\[\/(\d*)\]"),
    ]:
        for val in re.findall(regex, text):
            buttons.append(partial(func, int(val)))

    for val_1, val_2 in re.findall(r"\[(\d*)->(\d*)\]", text):
        buttons.append(partial(replace, int(val_1), int(val_2)))

    seen_numbers = set()

    for button_1 in buttons:
        result_1 = button_1(0)
        seen_numbers.add(result_1)
        for button_2 in buttons:
            result_2 = button_2(result_1)
            seen_numbers.add(result_2)
            for button_3 in buttons:
                result_3 = button_3(result_2)
                seen_numbers.add(result_3)

    return sum(seen_numbers)

@register(5, 2026, 2, False)
def buttons_2(text):
    buttons = [octal, bksp]
    for func, regex in [
        (add, r"\[(\d*)\]"),
        (multiply, r"\[\*(\d*)\]"),
        (divide, r"\[\/(\d*)\]"),
    ]:
        for val in re.findall(regex, text):
            buttons.append(partial(func, int(val)))

    for val_1, val_2 in re.findall(r"\[(\d*)->(\d*)\]", text):
        buttons.append(partial(replace, int(val_1), int(val_2)))

    seen_numbers = set()
    queue = []

    seen_numbers.add(0)
    for b in buttons:
        queue.append((0, b))

    while(len(queue)) > 0:
        input, button = queue.pop()
        answer = wrap(button, input)
        if answer not in seen_numbers:
            seen_numbers.add(answer)
            for b in buttons:
                queue.append((answer, b))


    for button_1 in buttons:
        result_1 = button_1(0)
        seen_numbers.add(result_1)
        for button_2 in buttons:
            result_2 = button_2(result_1)
            seen_numbers.add(result_2)
            for button_3 in buttons:
                result_3 = button_3(result_2)
                seen_numbers.add(result_3)

    return sum(seen_numbers)