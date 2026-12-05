    for value in list(result):
        for instruction in instructions:
            result.add(process_instruction(value, instruction))
