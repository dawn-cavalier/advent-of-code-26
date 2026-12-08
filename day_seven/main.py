from collections import defaultdict
from dataclasses import dataclass
from enum import Enum
import re


class Direction(Enum):
    IS_AT = 0
    IS_RELATIVE = 1
    IS_BETWEEN = 2
    IS_EXTENSION = 3


@dataclass(frozen=True)
class MapDirection():
    direction: Direction
    x: int | None = None
    y: int | None = None
    point_a: str | None = None
    point_b: str | None = None


def main():
    with open("day_seven/input", encoding="utf-8") as f:
        text = f.read()

    hat_map = create_map(text)
    for point, directions in hat_map.items():
        print(point)
        for direction in directions:
            print(direction)
    # print(part_one(hat_map))
    print(part_two(hat_map))


def part_one(shovel_map: dict[str, MapDirection]):
    position_map: dict[str, tuple[int, int]] = {}
    while True:
        for point, directions in shovel_map.items():
            for direction in directions:
                if point in position_map:
                    continue

                match direction.direction:
                    case Direction.IS_AT:
                        position_map[point] = (
                            int(direction.x), int(direction.y))
                    case Direction.IS_RELATIVE:
                        relative_point = direction.point_a
                        if relative_point not in position_map:
                            continue

                        position_map[point] = (
                            position_map[relative_point][0] + int(direction.x),
                            position_map[relative_point][1] + int(direction.y),
                        )
                    case Direction.IS_BETWEEN:
                        point_a = direction.point_a
                        if point_a not in position_map:
                            continue

                        point_b = direction.point_b
                        if point_b not in position_map:
                            continue

                        position_map[point] = (
                            (position_map[point_a][0] +
                             position_map[point_b][0]) // 2,
                            (position_map[point_a][1] +
                             position_map[point_b][1]) // 2,
                        )

        if "SHOVEL" in position_map:
            break
    return position_map["SHOVEL"]


def part_two(shovel_map: dict[str, list[MapDirection]]):
    position_map: dict[str, tuple[int, int]] = {}
    while True:
        with open("day_seven/test.txt", "w", encoding="utf-8") as f:
            f.write("")
        is_stable = True
        for point, directions in shovel_map.items():
            for direction in directions:
                point_a = direction.point_a
                point_b = direction.point_b
                if (
                    point in position_map and
                    (point_a is None or point_a in position_map) and
                    (point_b is None or point_b in position_map)
                ):
                    continue
                with open("day_seven/test.txt", "a", encoding="utf-8") as f:
                    f.write(f"('{point}', {direction})\n")

                match direction.direction:
                    case Direction.IS_AT:
                        position_map[point] = (
                            int(direction.x), int(direction.y))
                        is_stable = False
                    case Direction.IS_RELATIVE:
                        relative_point = direction.point_a
                        if relative_point in position_map:
                            position_map[point] = (
                                position_map[relative_point][0] +
                                direction.x,
                                position_map[relative_point][1] +
                                direction.y,
                            )
                            is_stable = False

                    case Direction.IS_BETWEEN:
                        point_a = direction.point_a
                        point_b = direction.point_b

                        if point_a in position_map and point_b in position_map:
                            position_map[point] = (
                                (
                                    position_map[point_a][0] +
                                    position_map[point_b][0]
                                ) // 2,
                                (
                                    position_map[point_a][1] +
                                    position_map[point_b][1]
                                ) // 2,
                            )
                            is_stable = False

                    case Direction.IS_EXTENSION:
                        center_point = direction.point_a
                        opposite_point = direction.point_b
                        if center_point in position_map and opposite_point in position_map:
                            diff_x = (
                                position_map[center_point][0] -
                                position_map[opposite_point][0]
                            )
                            diff_y = (
                                position_map[center_point][1] -
                                position_map[opposite_point][1]
                            )

                            position_map[point] = (
                                position_map[center_point][0] + diff_x,
                                position_map[center_point][1] + diff_y
                            )

        if "X" in position_map or is_stable:
            break

    with open("day_seven/found.txt", "w", encoding="utf-8") as f:
        for point in position_map.items():
            f.write(f"{point}\n")

    return position_map["X"]


def create_map(instructions: str) -> dict[str, set[MapDirection]]:
    hat_map: defaultdict[str, set[MapDirection]] = defaultdict(set)
    for instruction in instructions.split('\n'):
        result = re.match(
            r"^([A-Z]+) is at ([0-9]+),([0-9]+)$",
            instruction
        )
        if result:
            hat_map[result.group(1)].add(MapDirection(
                direction=Direction.IS_AT,
                x=int(result.group(2)),
                y=int(result.group(3)),
            ))

        result = re.match(
            r"^([A-Z]+) is ([+-][0-9]+),([+-][0-9]+) from ([A-Z]+)$",
            instruction
        )

        if result:
            hat_map[result.group(1)].add(MapDirection(
                direction=Direction.IS_RELATIVE,
                x=int(result.group(2)),
                y=int(result.group(3)),
                point_a=result.group(4),
            ))

            hat_map[result.group(4)].add(MapDirection(
                direction=Direction.IS_RELATIVE,
                x=-int(result.group(2)),
                y=-int(result.group(3)),
                point_a=result.group(1),
            ))

        result = re.match(
            r"^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$",
            instruction
        )
        if result:
            hat_map[result.group(1)].add(MapDirection(
                direction=Direction.IS_BETWEEN,
                point_a=result.group(2),
                point_b=result.group(3)
            ))
            hat_map[result.group(2)].add(MapDirection(
                direction=Direction.IS_EXTENSION,
                point_a=result.group(1),
                point_b=result.group(3)
            ))
            hat_map[result.group(3)].add(MapDirection(
                direction=Direction.IS_EXTENSION,
                point_a=result.group(1),
                point_b=result.group(2)
            ))

    old_count = -1
    new_count = 0
    while old_count != new_count:
        old_count = new_count
        new_count = 0
        for directions in hat_map.values():
            new_count += len(directions)
        new_shovel_map = find_similiar_points(hat_map)

        for point, map_directions in dict(new_shovel_map).items():
            for map_direction in map_directions:
                hat_map[point].add(map_direction)

    return hat_map


def find_similiar_points(hat_map: dict[str, set[MapDirection]]) -> dict[str, set[MapDirection]]:
    new_hat_map: defaultdict[str, set[MapDirection]] = defaultdict(set)
    # Points have same directions
    for point_a, map_directions_a in hat_map.items():
        for point_b, map_directions_b in hat_map.items():
            if point_a == point_b:
                continue
            for map_direction_a in map_directions_a:
                for map_direction_b in map_directions_b:
                    if map_direction_a != map_direction_b:
                        continue
                    new_hat_map[point_a] = hat_map[point_a] | hat_map[point_b]
                    new_hat_map[point_b] = hat_map[point_a] | hat_map[point_b]

    for point, map_directions in hat_map.items():
        for direction_a in map_directions:
            for direction_b in map_directions:
                if direction_a.direction is not Direction.IS_EXTENSION:
                    continue
                if direction_b.direction is not Direction.IS_EXTENSION:
                    continue
                if direction_a == direction_b:
                    continue

                if direction_a.point_a == direction_b.point_a:
                    new_hat_map[direction_a.point_b] = (
                        hat_map[direction_a.point_b] | hat_map[direction_b.point_b]
                    )
                    new_hat_map[direction_b.point_b] = (
                        hat_map[direction_a.point_b] | hat_map[direction_b.point_b]
                    )

                if direction_a.point_b == direction_b.point_b:
                    new_hat_map[direction_a.point_a] = (
                        hat_map[direction_a.point_a] | hat_map[direction_b.point_a]
                    )
                    new_hat_map[direction_b.point_a] = (
                        hat_map[direction_a.point_a] | hat_map[direction_b.point_a]
                    )

    return new_hat_map


if __name__ == "__main__":
    main()
