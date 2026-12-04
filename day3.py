file = open("day3.input")

TREE = '#'
forest_line = file.read().splitlines()

forest = []
for line in forest_line:
    forest.append(list(line))

artificial_forest_count = 0

for size in range(1, len(forest)):
    for x in range(len(forest) - size):
        for y in range(len(forest) - size):
            if forest[y][x] == TREE and forest[y][x + size] == TREE and forest[y + size][x] == TREE and forest[y + size][x + size] == TREE:
                artificial_forest_count += 1

print(artificial_forest_count)