file = open("day2.input")

pattern = list("roygbv")
input = list(file.read())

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

print(f"The normal program took: {steps} steps")
