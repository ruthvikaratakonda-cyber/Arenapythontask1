import os
from datetime import datetime


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def pause():
    input("\nPress Enter to continue...")


def get_int_input(prompt, min_value=None, max_value=None):
    while True:
        try:
            value = int(input(prompt))

            if min_value is not None and value < min_value:
                print(f"Value must be >= {min_value}")
                continue

            if max_value is not None and value > max_value:
                print(f"Value must be <= {max_value}")
                continue

            return value

        except ValueError:
            print("Please enter a valid number.")


def get_timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
