from D_maze_generator import Cell, check_neighbors

def check_open_neighbors(width:int, height: int, row: int,
                    col: int, grid: list[list[Cell]]) -> list[tuple[int, int]]:
    curr_cell = grid[row][col]
    neighbors = check_neighbors(width, height, row, col, grid)
    valid_neighbors = []
    for neighbor in neighbors:
        neighbor_row, neighbor_col = neighbor
        wall_closed = False
        if neighbor_row < row:
            wall_closed = curr_cell.north
        elif neighbor_row > row:
            wall_closed = curr_cell.south
        elif neighbor_col < col:
            wall_closed = curr_cell.west
        elif neighbor_col > col:
            wall_closed = curr_cell.east
        if wall_closed is False:
            valid_neighbors.append(neighbor)
    return valid_neighbors


def find_path(width: int, height: int, grid: list[list[Cell]], entry: tuple[int, int],
              exit_point: tuple[int, int]) -> dict:
    for row in grid:
        for cell in row:
            cell.visited = False
    queue = []
    curr_row,curr_col = entry
    curr_cell = grid[curr_row][curr_col]
    curr_cell.visited = True
    queue.append(entry)
    previous = {}
    while queue != []:
        curr_row,curr_col = queue[0]
        if (curr_row, curr_col) == exit_point:
            break
        queue.pop(0)
        neighbors = check_open_neighbors(width, height, curr_row, curr_col, grid)
        for neighbor in neighbors:
            next_row, next_col = neighbor
            next_cell = grid[next_row][next_col]
            if next_cell.visited is False:
                next_cell.visited = True
                queue.append((next_row, next_col))
                previous.update({(next_row, next_col): (curr_row, curr_col)})
    return previous


def final_path(path_coords: dict, entry, exit_point, grid) -> list:
    path = []
    curr_cell = exit_point
    while curr_cell != entry:
        path.append(curr_cell)
        curr_row, curr_col = curr_cell
        cell = grid[curr_row][curr_col]
        curr_cell = path_coords[curr_cell]
    path.append(entry)
    path.reverse()
    return path


def path_to_coords(path: list[tuple[int, int]]) -> str:
    final_path = ""
    for i in range(len(path) - 1):
        curr_row, curr_col = path[i]
        next_row, next_col = path[i + 1]
        if next_row < curr_row:
            final_path += "N"
        if next_row > curr_row:
            final_path += "S"
        if next_col < curr_col:
            final_path += "W"
        if next_col > curr_col:
            final_path += "E"
    return final_path

