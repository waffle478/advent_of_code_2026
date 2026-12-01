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
min = [[1000000, 0], [1000000, 0], [1000000, 0]]

for box in boxes:
    for i in range(3):
        if boxes[box] > max[i][0]:
            max.insert(i, [boxes[box], box])
            max.pop(-1)
            break
    for i in range(3):
        if boxes[box] < min[i][0]:
            min.insert(i, [boxes[box], box])
            min.pop(-1)
            break

solution0 = 1
solution1 = 1
for item in max:
    print(f"ID: {item[1]}\tCount: {item[0]}")
    solution0 *= int(item[1])

for item in min:
    print(f"ID: {item[1]}\tCount: {item[0]}")
    solution1 *= int(item[1])

print(f"Solution 0: {solution0}")
print(f"Solution 1: {solution1}")

endTime = int(time.time_ns())

print(f"Took: {(endTime - startTime)/1000} us")