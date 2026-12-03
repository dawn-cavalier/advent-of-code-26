ROAD = "roygbv"


def main():
    with open("day_two/input", encoding="utf-8") as f:
        text = f.read()

    new_text = part_two(text)
    part_one(new_text)


def part_one(text: str):
    distance = 0
    last_index = 0
    for letter in text:
        current_index = ROAD.index(letter)
        if current_index == last_index:
            distance += len(ROAD)
        elif current_index > last_index:
            distance += current_index - last_index
        else:
            distance += len(ROAD) + current_index - last_index

        last_index = current_index

    print(distance)


def part_two(text: str) -> str:
    text_dict: dict[str, int] = {}
    for letter in text:
        if letter not in text_dict:
            text_dict[letter] = 1
        else:
            text_dict[letter] += 1

    new_text = ""
    left_index = 0
    right_index = len(ROAD) - 1
    is_left = True

    while left_index <= right_index:
        if is_left:
            letter = ROAD[left_index]
            if letter in text_dict:
                new_text += letter * text_dict[letter]
                is_left = not is_left
            left_index += 1
        else:
            letter = ROAD[right_index]
            if letter in text_dict:
                new_text += letter * text_dict[letter]
            right_index -= 1

    return new_text


if __name__ == "__main__":
    main()
