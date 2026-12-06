from itertools import combinations
from math import sqrt
import re


def main():
    with open("day_six/input", encoding="utf-8") as f:
        text = f.read()

    connections: dict[int, set[int]] = build_connections_dict(text)
    print(part_one(connections))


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
