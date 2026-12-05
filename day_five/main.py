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
        # TODO: Make regex?
        open_index = text.find("[", offset)
        close_index = text.find("]", offset)
        offset = close_index + 1
        if offset == 0:
            break
        instruction = text[open_index+1:close_index]
        instructions.append(get_instruction(instruction))

    print(part_one(instructions))
    # print(part_two(instructions))


def part_one(instructions: list[Instruction]) -> int:
    result = {0}
    last_result = {0}
    for _ in range(3):
        new_result: set[int] = set()

        for value in list(last_result):
            for instruction in instructions:
                new_value = process_instruction(value, instruction)
                if new_value in new_result or new_value in result:
                    continue
                new_result.add(new_value)

        last_result = new_result
        result = result.union(new_result)

    return sum(result)


def part_two(instructions: list[Instruction]) -> int:
    result = {0}
    last_result = {0}
    while True:
        new_result: set[int] = set()

        for value in list(last_result):
            for instruction in instructions:
                new_value = process_instruction(value, instruction)
                if new_value in new_result or new_value in result:
                    continue
                new_result.add(new_value)

        if len(new_result) == 0:
            break
        last_result = new_result
        result = result.union(new_result)

    return sum(result)


def process_instruction(num: int, instruction: Instruction) -> int:
    match instruction.command:
        case Command.APPEND:
            if num == 0:
                return instruction.a
            result = num*10 + instruction.a
            if result > 9999:
                return num
            return result
        case Command.MULTIPLY:
            result = num * instruction.a
            if result > 9999:
                return num
            return result
        case Command.DIVIDE:
            return num // instruction.a
        case Command.REPLACE:
            str_num = str(num)
            str_num = str_num.replace(str(instruction.a), str(instruction.b))
            return int(str_num)
        case Command.OCTAL:
            str_num = oct(num)
            str_num = str_num[2:]
            result = int(str_num)
            if result > 9999:
                return num
            return int(str_num)
        case Command.BACKSPACE:
            return num // 10
        case _:
            raise ValueError(f"Unhandled command: {instruction.command.name}")
    return 0


def get_instruction(instruction: str) -> Instruction:
    result = re.search(r"^oct$", instruction)
    if result:
        return Instruction(Command.OCTAL)

    result = re.search(r"^bksp$", instruction)
    if result:
        return Instruction(Command.BACKSPACE)

    result = re.search(r"^(?P<A>[0-9])$", instruction)
    if result:
        return Instruction(Command.APPEND, a=int(result.group(1)))

    result = re.search(r"^\*(?P<A>[0-9])$", instruction)
    if result:
        return Instruction(Command.MULTIPLY, a=int(result.group(1)))

    result = re.search(r"^\/(?P<A>[0-9])$", instruction)
    if result:
        return Instruction(Command.DIVIDE, a=int(result.group(1)))

    result = re.search(r"^(?P<A>[0-9])->(?P<B>[0-9])$", instruction)
    if result:
        return Instruction(Command.REPLACE, a=int(result.group(1)), b=int(result.group(2)))

    raise ValueError(f"Invalid instruction {instruction}!")


if __name__ == "__main__":
    main()
