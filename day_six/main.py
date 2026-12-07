from itertools import combinations
from math import sqrt
import re


def main():
    with open("day_six/input", encoding="utf-8") as f:
        text = f.read()

    puzzle_pieces: dict[int, set[int]] = build_connections_dict(text)
    print(part_one(puzzle_pieces))
    print(part_two(puzzle_pieces))


def part_one(puzzle_pieces: dict[int, set[int]]) -> int:
    side_length = int(sqrt(len(puzzle_pieces)))
    if side_length % 2 == 0:
        # There is no center piece
        return -1

    piece, connectors = next(
        (piece, connectors)
        for piece, connectors
        in puzzle_pieces.items()
        if len(connectors) == 2
    )

    seen_pieces: set[int] = {piece}
    for _ in range(side_length // 2):
        combos = combinations(connectors, 2)
        for combo in combos:
            piece_one, piece_two = combo
            if piece_one in seen_pieces or piece_two in seen_pieces:
                continue

            shared_neighbors = get_shared_neighbor(
                peice_one_connections=puzzle_pieces[piece_one],
                peice_two_connections=puzzle_pieces[piece_two],
                ignored_neighbor=piece,
            )
            if len(shared_neighbors) == 0:
                continue

            seen_pieces = set(combo)
            piece = shared_neighbors[0]
            connectors = puzzle_pieces[piece]
            break

    return piece


def part_two(puzzle_pieces: dict[int, set[int]]) -> list[int]:
    side_length = int(sqrt(len(puzzle_pieces)))
    coordinate_dict = build_puzzle(puzzle_pieces)

    return [-1, -1]


def build_puzzle(puzzle_pieces: dict[int, set[int]]):
    corner_piece, corner_connectors = next(
        (piece, connectors)
        for piece, connectors
        in puzzle_pieces.items()
        if len(connectors) == 2
    )
    coordinate_dict = {
        corner_piece: (0, 0)
    }
    unchecked_squares: list[int] = []

    right = corner_connectors.pop()
    coordinate_dict[right] = (1, 0)
    unchecked_squares += list(puzzle_pieces[right])

    down = corner_connectors.pop()
    coordinate_dict[down] = (0, 1)
    unchecked_squares += list(puzzle_pieces[down])

    while len(unchecked_squares) > 0:
        piece = unchecked_squares.pop(0)
        if piece in coordinate_dict:
            continue

        neighbors = puzzle_pieces[piece]
        unchecked_squares += list(neighbors)

        neighbor_coordinates: list[tuple[int, int]] = []
        for neighbor in neighbors:
            if neighbor not in coordinate_dict:
                continue
            neighbor_coordinate = coordinate_dict[neighbor]
            neighbor_coordinates += [neighbor_coordinate]

        if len(neighbor_coordinates) == 1:
            x, y = neighbor_coordinates[0]
            if x > y:
                coordinate_dict[piece] = (x + 1, y)
            else:
                coordinate_dict[piece] = (x, y + 1)
            continue

        max_x = 0
        max_y = 0
        for x, y in neighbor_coordinates:
            max_x = max(x, max_x)
            max_y = max(y, max_y)

        coordinate_dict[piece] = (max_x, max_y)
    return coordinate_dict


def get_shared_neighbor(
    peice_one_connections: set[int],
    peice_two_connections: set[int],
    ignored_neighbor: int
) -> list[int]:
    shared_peices = peice_one_connections & peice_two_connections
    return [piece for piece in shared_peices if piece != ignored_neighbor]


def build_connections_dict(text: str):
    connections: dict[int, set[int]] = {}
    for line in text.split("\n"):
        nums = re.findall(r"[0-9]+", line)
        if len(nums) < 2:
            continue

        first = int(nums[0])
        for index in range(1, len(nums)):
            target_num = int(nums[index])
            if first in connections:
                connections[first].add(target_num)
            else:
                connections[first] = {target_num}

            if target_num in connections:
                connections[target_num].add(first)
            else:
                connections[target_num] = {first}

    return connections


if __name__ == "__main__":
    main()
