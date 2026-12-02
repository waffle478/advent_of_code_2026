file = open("day2.input")

pattern = list("roygbv")
normal_steps = list(file.read())

def robot_steps(input):
    steps = 0
    pos = 0

    for inp in input:
        if pattern[pos] == inp:
            steps += 6
        else:
            while pattern[pos] != inp:
                if pos == (len(pattern) - 1):
                    pos = 0
                else:   
                    pos += 1
                steps += 1
    return steps

print(f"The normal program took {robot_steps(normal_steps)} steps")

rearranged_steps = []


revised_pattern = list(reversed(pattern[1:]))
revised_pattern.insert(0, pattern[0])

print(f"The revised pattern is: {revised_pattern}")

for pat in revised_pattern:
    for inp in normal_steps:
        if inp == pat:
            rearranged_steps.append(inp)

print(f"The rearranged program took {robot_steps(rearranged_steps)} steps")