from dataclasses import dataclass
from enum import Enum
import re


class Direction(Enum):
    IS_AT = 0
    IS_RELATIVE = 1
    IS_BETWEEN = 2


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

    print(create_map(text))


def create_map(instructions: str) -> dict[str, MapDirection]:
    shovel_map: dict[str, MapDirection] = {}
    for instruction in instructions.split('\n'):
        result = re.match(
            r"^([A-Z]+) is at ([0-9]+),([0-9]+)$",
            instruction
        )
        if result:
            shovel_map[result.group(1)] = MapDirection(
                direction=Direction.IS_AT,
                x=result.group(2),
                y=result.group(3),
            )

        result = re.match(
            r"^([A-Z]+) is ([+-][0-9]+),([+-][0-9]+) from ([A-Z]+)$",
            instruction
        )

        if result:
            shovel_map[result.group(1)] = MapDirection(
                direction=Direction.IS_RELATIVE,
                x=result.group(2),
                y=result.group(3),
                point_a=result.group(4),
            )

        result = re.match(
            r"^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$",
            instruction
        )
        if result:
            shovel_map[result.group(1)] = MapDirection(
                direction=Direction.IS_BETWEEN,
                point_a=result.group(2),
                point_b=result.group(3)
            )

    return shovel_map


if __name__ == "__main__":
    main()
