from itertools import combinations

from utils.grid import Grid

grid = Grid('input.txt')
squares = 0

for i in range(grid.row_count - 1):
    trees = []
    for x in grid.walk_row(i):
        if x[2] == '#':
            trees.append(x[1])
            
    tree_combinations = list(combinations(trees, 2))
    for tree_combo in tree_combinations:
        distance = tree_combo[1] - tree_combo[0]
        bottom_left = grid.get(i + distance, tree_combo[0])
        bottom_right = grid.get(i + distance, tree_combo[1])
        if bottom_left[2] == '#' and bottom_right[2] == '#':
            squares += 1

print(squares)
