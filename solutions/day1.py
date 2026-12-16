if __name__ == "__main__":
    with open("input/day1", "r", encoding="utf-8") as file:
        ids = file.readlines()

    id_map = {}

    for id in ids:
        if id in id_map:
            id_map[id] += 1
            continue
        id_map[id] = 1

    top_3 = sorted(id_map, key=id_map.get)[:3]
    print(top_3)