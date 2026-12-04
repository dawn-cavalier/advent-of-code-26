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
    for start_row in range(side_length):
        for start_col in range(side_length):
            if forest[start_row][start_col] != "#":
                continue

            for distance in range(1, side_length):
                for y_offset in range(distance):
                    x_offset = distance - y_offset
                    if (
                        0 > start_row + y_offset or
                        start_row + y_offset >= side_length or
                        0 > start_col + x_offset or
                        start_col + x_offset >= side_length or
                        forest[start_row + y_offset][start_col + x_offset] != "#"
                    ):
                        continue

                    if (
                        0 > start_row + x_offset or
                        start_row + x_offset >= side_length or
                        0 > start_col - y_offset or
                        start_col - y_offset >= side_length or
                        forest[start_row + x_offset][start_col - y_offset] != "#"
                    ):
                        continue

                    if (
                        0 > start_row + x_offset or
                        start_row + x_offset + y_offset >= side_length or
                        0 > start_col + x_offset or
                        start_col + x_offset - y_offset >= side_length or
                        forest[start_row + x_offset + y_offset][start_col +
                                                          x_offset - y_offset] != "#"
                    ):
                        continue

                    count += 1

                    x_offset -= 1
                    y_offset += 1

    return count


if __name__ == "__main__":
    main()
