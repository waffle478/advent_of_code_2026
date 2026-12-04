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
            for skew in range(size):
                print(skew)
                print(x + skew)
                print(x - skew)
                print(y + skew)
                print(y - skew)
                if forest[y][x + skew] == TREE and forest[y + skew][x + size] == TREE and forest[y + size - skew][x] == TREE and forest[y + size][x + size - skew] == TREE:
                	artificial_forest_count += 1

print(artificial_forest_count)