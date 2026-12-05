from utils.grid import Grid

grid = Grid('input.txt')
squares = 0

# Find top left candidates
for i in range(grid.row_count - 1):
    for x in list(grid.walk_row(i))[:-1]:
        if x[2] == '#':
            top_left = x

            # Search for a top right candidate
            for search_column in range(x[1] + 1, grid.column_count):
                for search_row in range(x[0], grid.row_count - 1):
                    c = grid.get(search_row, search_column)
                    if c[2] == '#':
                        top_right = c
                        x_distance = top_right[1] - top_left[1]
                        y_distance = top_right[0] - top_left[0]
                        
                        # Search for bottom right match
                        bottom_right = grid.get(top_right[0] + x_distance, top_right[1] - y_distance)
                        if bottom_right[2] == '#':
                            # Search for bottom left match
                            bottom_left = grid.get(bottom_right[0] - y_distance, bottom_right[1] - x_distance)
                            if bottom_left[2] == '#':
                                squares += 1

print(squares)
