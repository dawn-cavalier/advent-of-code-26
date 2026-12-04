from pathlib import Path


def main():
    with open("day_four/input", encoding="utf-8") as f:
        text = f.read()
        # part_one(text)
        part_two(text)


def part_one(barcodes: str):
    cost = 0
    for barcode in barcodes.split("\n"):
        if len(barcode) == 0:
            continue

        nonwildcards = {c for c in barcode if c != "?"}

        if len(nonwildcards) == 0:
            cost += 1
            continue

        if len(nonwildcards) == 1:
            cost += 1
            continue

        barcode_length = len(barcode)

        for instruction_length in range(len(nonwildcards), barcode_length + 1):
            index = 0
            instruction = barcode[index:index+instruction_length]
            index += instruction_length

            while index < barcode_length:
                instruction = string_collapse(
                    instruction,
                    barcode[index:index+instruction_length]
                )

                index += instruction_length

            if len(instruction) > 0:
                # with open("day_four/output", "a") as file:
                #     file.write(f"[{barcode}]: {instruction}\n")
                cost += len(instruction)
                break

        cost += 0

    print(cost)


def part_two(barcodes: str):
    barcode = barcodes.replace("\n", "")
    cost = 0
    nonwildcards = {c for c in barcode if c != "?"}
    barcode_length = len(barcode)

    for instruction_length in range(len(nonwildcards), barcode_length + 1):
        index = 0
        instruction = barcode[index:index+instruction_length]
        index += instruction_length

        while index < barcode_length:
            instruction = string_collapse(
                instruction,
                barcode[index:index+instruction_length]
            )

            index += instruction_length

        if len(instruction) > 0:
            # with open("day_four/output", "a") as file:
            #     file.write(f"[{barcode}]: {instruction}\n")
            cost += len(instruction)
            break

    print(cost)


def string_collapse(str1: str, str2: str) -> str:
    new_str = ""
    for index, char in enumerate(str1):
        if index >= len(str2):
            new_str += char
            continue

        if char == "?" and str2[index] == "?":
            new_str += "?"
            continue

        if char == "?":
            new_str += str2[index]
            continue

        if str2[index] == "?":
            new_str += char
            continue

        if char == str2[index]:
            new_str += char
            continue

        return ""

    return new_str


def create_barcode(instructions: str, length: int) -> str:
    new_barcode = ""

    if len(instructions) == 0 or length <= 0:
        return ""

    while len(new_barcode) < length:
        new_barcode += instructions

    new_barcode = new_barcode[:length]

    return new_barcode


def barcode_compare(barcode1: str, barcode2: str) -> bool:
    if len(barcode1) != len(barcode2):
        return False

    for index, char in enumerate(barcode1):
        if char == "?" or barcode2[index] == "?":
            continue

        if barcode2[index] != char:
            return False
    return True


if __name__ == "__main__":
    main()
