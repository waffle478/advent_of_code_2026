import time

startTime = int(time.time_ns())

input = open("day1.input")

numbers = input.read().split('\n')[:-1]

boxes = dict()

for number in numbers:
    try:
        boxes[str(number)] += 1
    except:
        boxes.update({str(number): 1})

max = [[0, 0], [0, 0], [0, 0]]

for box in boxes:
    for i in range(3):
        if boxes[box] > max[i][0]:
            max.insert(i, [boxes[box], box])
            max.pop(-1)
            break

solution = 1
for item in max:
    print(f"ID: {item[1]}\tCount: {item[0]}")
    solution *= int(item[1])

print(solution)

endTime = int(time.time_ns())

print(f"Took: {(endTime - startTime)/1000} us")