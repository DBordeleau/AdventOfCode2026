def solve_barcode(barcode: str) -> int:
    if bool(barcode) and barcode == "?" * len(barcode):
        return 1

    dedup_barcode = set(barcode)
    if "?" in dedup_barcode:
        dedup_barcode.remove("?")

    if len(dedup_barcode) == 1:
        return 1

    n = 1
    while n < len(barcode):
        slices = [barcode[i : i + n] for i in range (0, len(barcode), n)]
        slice_map = {} # index -> letters seen
        for slice in slices:
            i = 0
            while i < len(slice):
                if slice[i] == "?":
                    i += 1
                    continue
                if i not in slice_map:
                    slice_map[i] = set(slice[i])
                    i += 1
                    continue
                slice_map[i].add(slice[i])
                i += 1
                continue
        max_len = max((len(s) for s in slice_map.values()), default=0)
        if max_len <= 1:
            return n
        n += 1
        continue
    return len(barcode)

def solve_part1(barcodes: list[str]) -> int:
    ans = 0
    for barcode in barcodes:
        ans += solve_barcode(barcode)
    return ans

def main():
    with open("input/day4", "r", encoding="utf-8") as file:
        barcode = file.read().replace("\n", "")
        # barcodes = file.read().splitlines()

    # part1_ans = solve_part1(barcodes)
    # print(f"Part 1 Solution: {part1_ans}")

    part2_ans = solve_barcode(barcode)
    print(f"Part 2 Solution: {part2_ans}")

if __name__ == "__main__":
    main()