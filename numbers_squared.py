"""Print a square with numbers diagonally (up and down)"""

def pretty_print(head_list):
    """Pretty print the lists"""
    for row in head_list:
        print(" ".join(f"{num:02}" for num in row))

# example
# pretty_print([  [1,  3,  4, 10],
#                 [2,  5,  9, 11],
#                 [6,  8, 12, 15],
#                 [7, 13, 14, 16]])

result = []

SIZE = 7
CURRENT_NUMBER = 0

DIRECTION = True

def do_top_half(in_scope_current_cords, direction_up_or_down, current_number):
    """Fixes the top half."""
    if direction_up_or_down:
        current_number += 1
        result[in_scope_current_cords["y"]].append(current_number)
        for y in range(in_scope_current_cords["y"],0,-1):
            current_number += 1
            result[y-1].append(current_number)
    else:
        for the_list in result:
            current_number += 1
            the_list.append(current_number)
    return current_number

def do_bottom_half(current_start_cords, direction_up_or_down, current_number):
    """Fixes the bottom half."""
    if direction_up_or_down:
        for _ in range(current_start_cords["x"],SIZE):
            current_number += 1
            result[current_start_cords["y"]].append(current_number)

            current_start_cords["y"]-=1
    else:
        for number_of_list in range(current_start_cords["x"],len(result)):
            current_number += 1
            result[number_of_list].append(current_number)
    return current_number

for the_row in range(0,SIZE):
    start_cords = {
        "x": 0,
        "y": the_row
    }
    result.append([])
    CURRENT_NUMBER = do_top_half(start_cords, DIRECTION, CURRENT_NUMBER)
    DIRECTION = not DIRECTION

for x in range(1,SIZE):
    start_cords = {
        "x": x,
        "y": SIZE-1
    }
    CURRENT_NUMBER = do_bottom_half(start_cords, DIRECTION, CURRENT_NUMBER)
    DIRECTION = not DIRECTION

pretty_print(result)
