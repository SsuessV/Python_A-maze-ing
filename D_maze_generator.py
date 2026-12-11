import random

class Cell:
    def __init__(self) -> None:
        self.north = True
        self.east = True
        self.south = True
        self.west = True
        self.visited = False
        self.blocked = False
        self.path = False

    def hex_output(self) -> str:
        value_north = 1
        value_east = 2
        value_south = 4
        value_west = 8
        total_value = 0
        if self.north is True:
            total_value += value_north
        if self.east is True:
            total_value += value_east
        if self.south is True:
            total_value += value_south
        if self.west is True:
            total_value += value_west
        return format(total_value, "X")


class MazeGenerator:
    def __init__(self, width: int, height: int, perfect: bool) -> None:
        self.width = width
        self.height = height
        self.perfect = perfect
        self.path = ""

    def generate(self) -> list[list[Cell]]:
        grid = self.create_grid()
        self.forty_two(grid)
        self.maze_generator(grid)
        if self.perfect is False:
            self.dead_end_removal(grid)
        return grid

    def solution(self, grid, entry: tuple[int, int], exit_point: tuple[int, int]) -> str:
        path_coords = self.find_path(grid, entry, exit_point)
        shortest_path = self.final_path(path_coords, entry, exit_point, grid)
        self.path = self.path_to_coords(shortest_path)

    def is_inside(self, row: int, col: int) -> bool:
        if row >= 0 and row < self.height and col >= 0 and col < self.width:
            return True
        else:
            return False

    def check_neighbors(self, row: int, col: int, grid: list[list[Cell]]) -> list[tuple[int, int]]:
        neighbors = []
        directions = [(0, -1), (0, +1), (-1, 0), (+1, 0)]
        for direction in directions:
            neighbor_row = row + direction[0]
            neighbor_col = col + direction[1]
            if (
                self.is_inside(neighbor_row, neighbor_col) 
                and grid[neighbor_row][neighbor_col].visited is False
                and grid[neighbor_row][neighbor_col].blocked is False
            ):
                neighbor_cell = grid[neighbor_row][neighbor_col]
                neighbors.append((neighbor_row, neighbor_col))
        return neighbors

    def wall_removal(self, curr_row: int, curr_col: int, next_row: int,
                     next_col: int, grid: list[list[Cell]]) -> None:
        curr_cell = grid[curr_row][curr_col]
        next_cell = grid[next_row][next_col]
        if next_row < curr_row:
            curr_cell.north = False
            next_cell.south = False
        elif next_row > curr_row:
            curr_cell.south = False
            next_cell.north = False 
        elif next_col < curr_col:
            curr_cell.west = False
            next_cell.east = False
        elif next_col > curr_col:
            curr_cell.east = False
            next_cell.west = False

    def create_grid(self) -> list[list[Cell]]:
        grid = [[Cell() for column in range(self.width)] for rows in range(self.height)]
        return grid

    def maze_generator(self, grid: list[list[Cell]]) -> None:
        active = []
        curr_row = random.randrange(0, self.height)
        curr_col = random.randrange(0, self.width)
        active.append((curr_row, curr_col))
        curr_cell = grid[curr_row][curr_col]
        curr_cell.visited = True
        while active != []:
            curr_row, curr_col = active[-1]
            curr_cell = grid[curr_row][curr_col]
            neighbors = self.check_neighbors(curr_row, curr_col, grid)
            if neighbors == []:
                active.pop()
            else:
                next_row, next_col = random.choice(neighbors)
                next_cell = grid[next_row][next_col]
                self.wall_removal(curr_row, curr_col, next_row, next_col, grid)
                next_cell.visited = True 
                active.append((next_row, next_col))

    def forty_two(self, grid: list[list[Cell]]) -> None:
        if self.height < 9 or self.width < 9:
            print("[WARNING] The given dimensions are too small "
                  "to add the number '42' in the middle of the maze.")
            return
        start_row = int((self.height - 5) / 2)
        start_col_four = int((self.width - 7) / 2)
        start_col_two = start_col_four + 4
        start_cell_four = grid[start_row][start_col_four]
        start_cell_four.blocked = True
        start_cell_two = grid[start_row][start_col_two]
        start_cell_two.blocked = True
        for cell in range(2):
            next_row = start_row + 1
            next_cell = grid[next_row][start_col_four]
            next_cell.blocked = True
            start_row = next_row
        for cell in range(2):
            next_col = start_col_four + 1
            next_cell = grid[start_row][next_col]
            next_cell.blocked = True
            start_col_four = next_col
        for cell in range(2):
            next_row = start_row + 1
            next_cell = grid[next_row][start_col_four]
            next_cell.blocked = True        
            start_row = next_row
        start_row = int((self.height - 5) / 2)
        for cell in range(2):
            next_col = start_col_two + 1
            next_cell = grid[start_row][next_col]
            next_cell.blocked = True
            start_col_two = next_col
        for cell in range(2):
            next_row = start_row + 1
            next_cell = grid[next_row][start_col_two]
            next_cell.blocked = True
            start_row = next_row
        for cell in range(2):
            next_col = start_col_two - 1
            next_cell = grid[start_row][next_col]
            next_cell.blocked = True
            start_col_two = next_col
        for cell in range(2):
            next_row = start_row + 1
            next_cell = grid[next_row][start_col_two]
            next_cell.blocked = True        
            start_row = next_row
        for cell in range(2):
            next_col = start_col_two + 1
            next_cell = grid[start_row][next_col]
            next_cell.blocked = True
            start_col_two = next_col

    def find_dead_end(self, row: int, col: int, grid: list[list[Cell]]) -> tuple[int, int] | None:
        wall_count = 0
        cell = grid[row][col]
        if cell.blocked is True:
            return None
        if cell.north is True:
            wall_count += 1
        if cell.east is True:
            wall_count += 1
        if cell.south is True:
            wall_count += 1
        if cell.west is True:
            wall_count += 1
        if wall_count == 3:
            return (row, col)
        return None

    def check_dead_end_neighbors(self, row: int, col: int, grid: list[list[Cell]]) -> list[tuple[int, int]]:
        curr_cell = grid[row][col]
        neighbors = self.check_neighbors(row, col, grid)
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
            if wall_closed is True:
                valid_neighbors.append(neighbor)
        return valid_neighbors

    def dead_end_removal(self, grid: list[list[Cell]]):
        dead_ends = []
        curr_row = 0
        for row in grid:
            curr_col = 0
            for cell in row:
                if self.find_dead_end(curr_row, curr_col, grid) is not None:
                    dead_ends.append((curr_row, curr_col))
                curr_col += 1
            curr_row += 1
        for row in grid:
            for cell in row:
                cell.visited = False
        for cell in dead_ends:
            curr_row, curr_col = cell
            if self.find_dead_end(curr_row, curr_col, grid) is not None:
                neighbors = self.check_dead_end_neighbors(curr_row, curr_col, grid)
                if neighbors != []:
                    neighbor = random.choice(neighbors)
                    next_row, next_col = neighbor
                    self.wall_removal(curr_row, curr_col, next_row, next_col, grid)
            else:
                continue

    def check_open_neighbors(self, row: int, col: int, grid: list[list[Cell]]) -> list[tuple[int, int]]:
        curr_cell = grid[row][col]
        neighbors = self.check_neighbors(row, col, grid)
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

    def find_path(self, grid: list[list    [Cell]], entry: tuple[int, int], exit_point: tuple[int, int]) -> dict:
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
            neighbors = self.check_open_neighbors(curr_row, curr_col, grid)
            for neighbor in neighbors:
                next_row, next_col = neighbor
                next_cell = grid[next_row][next_col]
                if next_cell.visited is False:
                    next_cell.visited = True
                    queue.append((next_row, next_col))
                    previous.update({(next_row, next_col): (curr_row, curr_col)})
        return previous


    def final_path(self, path_coords: dict, entry, exit_point, grid) -> list:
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

    def path_to_coords(self, path: list[tuple[int, int]]) -> str:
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
