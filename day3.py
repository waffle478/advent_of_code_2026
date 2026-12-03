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
            if forest[x][y] == TREE and forest[x][y + size] == TREE and forest[x + size][y] == TREE and forest[x + size][y + size] == TREE:
                artificial_forest_count += 1

print(artificial_forest_count)