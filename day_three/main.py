def main():
    with open("day_three/input", encoding="utf-8") as f:
        text = f.read()

    forest = text.split("\n")
    # square_count = part_one(forest)
    square_count = part_two(forest)
    print(square_count)


def part_one(forest: list[str]) -> int:
    side_length = len(forest)
    if side_length != len(forest[0]):
        return -1

    count = 0
    for top in range(side_length):
        for left in range(side_length):
            if forest[top][left] != "#":
                continue
            for right in range(left + 1, side_length):
                if forest[top][right] != "#":
                    continue
                bottom = top + right - left
                if bottom >= side_length:
                    continue
                if forest[bottom][left] == "#" and forest[bottom][right] == "#":
                    count += 1

    return count


def part_two(forest: list[str]) -> int:
    side_length = len(forest)
    if side_length != len(forest[0]):
        return -1

    count = 0
    for left_top in range(side_length):
        for left_side in range(side_length):
            if forest[left_top][left_side] != "#":
                continue

    return count


if __name__ == "__main__":
    main()
