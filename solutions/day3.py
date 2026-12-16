from itertools import combinations

# Returns a set of tuples containing (x, y) coordinate pairs of every tree
def find_trees(grid: list[str]) -> set[tuple[int, int]]:
    row = 0
    col = 0
    tree_set = set()
    
    while col < len(grid):
        while row < len(grid[0]):
            if grid[col][row] != "#":
                row += 1
                continue
            tree_set.add((row, col))
            row += 1
        row = 0
        col += 1
        continue
    return tree_set

def count_squares(grid: list[str], tree_set: set[tuple[int, int]]) -> int:
    ans = 0

    for tree in tree_set:
        x, y = tree
        d = 1
        while x + d < len(grid[x]) and y + d < len(grid):
            if (x+d, y) in tree_set and (x, y+d) in tree_set and (x+d, y+d) in tree_set:
                ans += 1
            d += 1
    return ans

def count_rotated_squares(grid: list[str], tree_set: set[tuple[int, int]]) -> int:
    pairs = combinations(tree_set, 2)
    squares = set()

    for tree_1, tree_2 in pairs:
        x1, y1 = tree_1
        x2, y2 = tree_2

        dx = x2 - x1
        dy = y2 - y1

        tree_3 = (x1 - dy, y1 + dx)
        tree_4 = (x2 - dy, y2 + dx)

        if tree_3 in tree_set and tree_4 in tree_set:
            squares.add(frozenset((tree_1, tree_2, tree_3, tree_4)))
    return len(squares)
    
def main():
    with open("input/day3", "r", encoding="utf-8") as file:
        grid = file.read().splitlines()

    tree_set = find_trees(grid)

    part1_ans = count_squares(grid, tree_set)
    part2_ans = count_rotated_squares(grid, tree_set)

    print(f"Part 1 Solution: {part1_ans}")
    print(f"Part 2 Solution: {part2_ans}")

if __name__ == "__main__":
    main()