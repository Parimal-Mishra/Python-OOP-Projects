import random
import string


def input_is_valid(msg, start=0, end=None):
    while True:
        inp = input(msg)

        if not inp.isdecimal():
            print("Invalid input. Please enter a number.")
            continue

        value = int(inp)
        if start is not None and end is not None:
            if not (start <= value <= end):
                print(f"Invalid range. Please enter a number between {start} and {end}.")
                continue

        return value


def generate_id(length=8):
    characters = string.ascii_uppercase + string.digits
    return ''.join(random.choice(characters) for _ in range(length))
