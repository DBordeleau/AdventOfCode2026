def solve_part1(input: str) -> int:
    r_map = { "o": 1, "y": 2, "g": 3, "b": 4, "v": 5, "r": 6 }
    o_map = { "y": 1, "g": 2, "b": 3, "v": 4, "r": 5, "o": 6 }
    y_map = { "g": 1, "b": 2, "v": 3, "r": 4, "o": 5, "y": 6 }
    g_map = { "b": 1, "v": 2, "r": 3, "o": 4, "y": 5, "g": 6 }
    b_map = { "v": 1, "r": 2, "o": 3, "y": 4, "g": 5, "b": 6}
    v_map = { "r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6 }

    top_map = {"r": r_map, "o": o_map, "y": y_map, "g": g_map, "b": b_map, "v": v_map}

    prev = "r"
    ans = 0
    for char in input:
        ans += top_map[prev][char]
        prev = char
    return ans

def solve_part2(input: str) -> str:
    count_map = {}
    for char in input:
        if char not in count_map:
            count_map[char] = 1
            continue
        count_map[char] += 1

    ans = ""
    ans += "r" * count_map["r"]
    ans += "v" * count_map["v"]
    ans += "g" * count_map["g"]
    ans += "y" * count_map["y"]
    ans += "o" * count_map["o"]
    return ans
    
def main():
    with open("input/day2", "r", encoding="utf-8") as file:
        waypoints = file.read().replace("\n", "")

    part1_ans = solve_part1(waypoints)
    part2_ans = solve_part1(solve_part2(waypoints))

    print(f"Part 1 Solution: {part1_ans}")
    print(f"Part 2 Solution: {part2_ans}")

if __name__ == "__main__":
    main()