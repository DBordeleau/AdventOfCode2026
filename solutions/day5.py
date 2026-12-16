from itertools import product
import re

def press_button(button: str, val: int) -> int:
    is_digit = bool(re.fullmatch(r"[0-9]+", button))

    if is_digit:
        if val == 0:
            return int(button)
        return int(str(val) + button) if int(str(val) + button) < 10000 else val
    if button.startswith("/"):
        return val // int(button[-1])
    if button.startswith("*"):
        return val * int(button[-1]) if (val * int(button[-1])) < 10000 else val 
    if button[2] == ">":
        return int(str(val).replace(button[0], button[-1]))
    if button == "oct":
        if val == 0:
            return 0
        return int(oct(val)[2:]) if int(oct(val)[2:]) < 10000 else val
    if button == "bksp":
        if len(str(val)) == 1:
            return 0
        else:
            val = str(val)[:-1]
            return int(val)


def main():
    with open("input/day5", "r", encoding="utf-8") as file:
        buttons = (file.read().replace("\n", "")).split(" ")

    results = set()
    for i in range(1, len(buttons) + 1):
        button_perms = product(buttons, repeat=i)
        for button_combo in button_perms:
            val = 0
            for button in button_combo:
                button = button.removeprefix("[")
                button = button.removesuffix("]")
                val = press_button(button, val)
            results.add(val)
    print(sum(results))

if __name__ == "__main__":
    main()