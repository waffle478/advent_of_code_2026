file = open("day5.input")

data = file.read().split(' ')

def split_values(instruction):
    values = instruction.split("->")
    return values[0][1:], values[1][:-1]

def do_instruction(value, instruction):

    if "bksp" in instruction:
        value = int(value/10)
    elif "oct" in instruction:
        value = int(oct(value).split("o")[1])
    elif "->" in instruction:
        switch_from, switch_to = split_values(instruction)
        new_value = 0
        for val in str(value):
            if val == switch_from:
                val = switch_to
            new_value *= 10
            new_value += int(val)
        value = new_value
    elif "*" in instruction:
        value *= int(instruction[2:-1])
    elif "/" in instruction:
        value /= int(instruction[2:-1])
        value = int(value)
    else:
        value *= pow(10, len(instruction) - 2)
        value += int(instruction[1:-1])
    return value

