import cProfile


def main():
    with open("day_three/input", encoding="utf-8") as f:
        text = f.read()

    forest = text.split("\n")
    # square_count = part_one(forest)
    # square_count = part_two(forest)
    square_count = part_two_v2(text)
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
    for start_row in range(side_length - 1):
        for start_col in range(side_length - 1):
            if forest[start_row][start_col] != "#":
                continue

            target_length = max(
                side_length - start_col,
                side_length - start_row
            )

            for distance in range(1, target_length):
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
                        start_row + distance >= side_length or
                        0 > start_col + x_offset or
                        start_col + x_offset - y_offset >= side_length or
                        forest[start_row + distance][start_col +
                                                     x_offset - y_offset] != "#"
                    ):
                        continue

                    count += 1

                    x_offset -= 1
                    y_offset += 1

    return count


def part_two_v2(text: str) -> int:
    side_length = text.index("\n")
    forest_line = text.replace("\n", "")

    count = 0
    for index, char in enumerate(forest_line):
        if char != "#":
            continue

        x = index % side_length
        y = index // side_length
        gap_x = side_length - x
        gap_y = side_length - y

        if gap_x == 1 or gap_y == 1:
            continue

        target_length = gap_y
        if gap_x > gap_y:
            target_length = gap_x

        for distance in range(1, target_length):
            gap = side_length - distance

            for y_offset in range(distance):
                x_offset = distance - y_offset
                if y >= gap:
                    continue

                if (
                    x - y_offset >= gap or
                    x - y_offset < 0
                ):
                    continue

                forward_down_rotation = (y_offset * side_length) + x_offset
                backward_down_rotation = (x_offset * side_length) - y_offset
                forward_backward_down_rotation = forward_down_rotation + backward_down_rotation

                corner_one = index + forward_down_rotation
                corner_two = index + backward_down_rotation
                corner_three = index + forward_backward_down_rotation

                if (
                    forest_line[corner_one] == "#" and
                    forest_line[corner_two] == "#" and
                    forest_line[corner_three] == "#"
                ):
                    count += 1

    return count


if __name__ == "__main__":
    cProfile.run("main()")
