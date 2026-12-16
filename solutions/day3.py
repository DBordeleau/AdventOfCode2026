def solve_part1(input: list[str]) -> int:
    ans = 0

    top_left = (0, 0)
    top_right = (0, len(input[0]) - 1)
    bottom_left = (len(input) - 1, 0)
    bottom_right = (len(input) - 1, len(input[0]) - 1)

    while bottom_right[0] >= 0:
        while (top_left[0] < len(input) - 1):
            if (top_left == "#" and top_right == "#" and bottom_left == "#" and bottom_right == "#"):
                ans += 1
            elif (top_right == "#" and bottom_right == "#"):
                top_left = (top_left[0] + 1, top_left[1])
                bottom_left = (bottom_left[0] + 1, bottom_left[1])
            top_left = (0, 0)
            bottom_left = (bottom_left[0] - 1, 0)
            bottom_right[1] -= 1

    return ans
    
def main():
    with open("input/day3", "r", encoding="utf-8") as file:
        grid = file.read().splitlines()

    part1_ans = solve_part1(grid)

    print(f"Part 1 Solution: {part1_ans}")

if __name__ == "__main__":
    main()