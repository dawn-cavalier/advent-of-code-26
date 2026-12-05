import re
from enum import Enum
from dataclasses import dataclass


class Command(Enum):
    APPEND = 0
    MULTIPLY = 1
    DIVIDE = 2
    REPLACE = 3
    OCTAL = 4
    BACKSPACE = 5


@dataclass(frozen=True)
class Instruction():
    command: Command
    a: int | None = None
    b: int | None = None


def main():
    with open("day_five/input", encoding="utf-8") as f:
        text = f.read()

    instructions: list[Instruction] = []
    offset = 0
    while True:
        open_index = text.find("[", offset)
        close_index = text.find("]", offset)
        offset = close_index + 1
        if offset == 0:
            break
        instruction = text[open_index+1:close_index]
        instructions.append(get_instruction(instruction))

    for instruction in instructions:
        print(instruction)
    return


def get_instruction(instruction: str) -> Instruction:
    result = re.search(r"^oct$", instruction)
    if result:
        return Instruction(Command.OCTAL)

    result = re.search(r"^bksp$", instruction)
    if result:
        return Instruction(Command.BACKSPACE)

    result = re.search(r"^(?P<A>[0-9])$", instruction)
    if result:
        return Instruction(Command.APPEND, a=result.group(1))

    result = re.search(r"^\*(?P<A>[0-9])$", instruction)
    if result:
        return Instruction(Command.MULTIPLY, a=result.group(1))

    result = re.search(r"^\/(?P<A>[0-9])$", instruction)
    if result:
        return Instruction(Command.DIVIDE, a=result.group(1))

    result = re.search(r"^(?P<A>[0-9])->(?P<B>[0-9])$", instruction)
    if result:
        return Instruction(Command.REPLACE, a=result.group(1), b=result.group(2))

    raise ValueError(f"Invalid instruction {instruction}!")

def part_one(instructions: list[Instruction]):
    return


if __name__ == "__main__":
    main()
