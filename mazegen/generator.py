import random


class Cell:
    """initiates the cells that make up the maze's grid"""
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
    """initiates the maze"""
    def __init__(self, width: int, height: int,
                 perfect: bool, seed: int | None) -> None:
        self.width = width
        self.height = height
        self.perfect = perfect
        self.seed = seed
        self.grid: list[list[Cell]] = []
        self.path = ""
        self.rng = random.Random(seed)

    def generate(self) -> None:
        """main method for generating the maze"""
        self.grid = self.create_grid()
        self.forty_two()
        self.maze_generator()
        if self.perfect is False:
            self.dead_end_removal()

    def solution(self, entry: tuple[int, int],
                 exit_point: tuple[int, int]) -> None:
        """main method for finding the shortest path"""
        path_coords = self.find_path(entry, exit_point)
        shortest_path = self.final_path(path_coords, entry, exit_point)
        self.path = shortest_path
        self.path_directions = self.path_to_coords(shortest_path)


    def is_inside(self, row: int, col: int) -> bool:
        """checks that the current cells is withing the maze's boundaries"""
        if row >= 0 and row < self.height and col >= 0 and col < self.width:
            return True
        else:
            return False

    def check_neighbors(self, row: int, col: int) -> list[tuple[int, int]]:
        """checks that the current's cell neighboring cells are
        not blocked, not already visited and within the maze's boundaries"""
        neighbors = []
        directions = [(0, -1), (0, +1), (-1, 0), (+1, 0)]
        for direction in directions:
            neighbor_row = row + direction[0]
            neighbor_col = col + direction[1]
            if (
                self.is_inside(neighbor_row, neighbor_col)
                and self.grid[neighbor_row][neighbor_col].visited is False
                and self.grid[neighbor_row][neighbor_col].blocked is False
            ):
                neighbors.append((neighbor_row, neighbor_col))
        return neighbors

    def wall_removal(self, curr_row: int, curr_col: int,
                     next_row: int, next_col: int) -> None:
        """removes the walls between two cells"""
        curr_cell = self.grid[curr_row][curr_col]
        next_cell = self.grid[next_row][next_col]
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
        """creates the initial maze grid"""
        grid = [[Cell() for column in range(self.width)]
                for rows in range(self.height)]
        return grid

    def maze_generator(self) -> None:
        """Growing Tree Algorithm"""
        active = []
        curr_row = self.rng.randrange(0, self.height)
        curr_col = self.rng.randrange(0, self.width)
        active.append((curr_row, curr_col))
        curr_cell = self.grid[curr_row][curr_col]
        curr_cell.visited = True
        while active != []:
            curr_row, curr_col = active[-1]
            curr_cell = self.grid[curr_row][curr_col]
            neighbors = self.check_neighbors(curr_row, curr_col)
            if neighbors == []:
                active.pop()
            else:
                next_row, next_col = self.rng.choice(neighbors)
                next_cell = self.grid[next_row][next_col]
                self.wall_removal(curr_row, curr_col, next_row, next_col)
                next_cell.visited = True
                active.append((next_row, next_col))

    def forty_two(self) -> None:
        """sets the 42 in the middle of the maze"""
        if self.height < 9 or self.width < 9:
            print("[WARNING] The given dimensions are too small "
                  "to add the number '42' in the middle of the maze.")
            return
        start_row = int((self.height - 5) / 2)
        start_col_four = int((self.width - 7) / 2)
        start_col_two = start_col_four + 4
        start_cell_four = self.grid[start_row][start_col_four]
        start_cell_four.blocked = True
        start_cell_two = self.grid[start_row][start_col_two]
        start_cell_two.blocked = True
        for cell in range(2):
            next_row = start_row + 1
            next_cell = self.grid[next_row][start_col_four]
            next_cell.blocked = True
            start_row = next_row
        for cell in range(2):
            next_col = start_col_four + 1
            next_cell = self.grid[start_row][next_col]
            next_cell.blocked = True
            start_col_four = next_col
        for cell in range(2):
            next_row = start_row + 1
            next_cell = self.grid[next_row][start_col_four]
            next_cell.blocked = True
            start_row = next_row
        start_row = int((self.height - 5) / 2)
        for cell in range(2):
            next_col = start_col_two + 1
            next_cell = self.grid[start_row][next_col]
            next_cell.blocked = True
            start_col_two = next_col
        for cell in range(2):
            next_row = start_row + 1
            next_cell = self.grid[next_row][start_col_two]
            next_cell.blocked = True
            start_row = next_row
        for cell in range(2):
            next_col = start_col_two - 1
            next_cell = self.grid[start_row][next_col]
            next_cell.blocked = True
            start_col_two = next_col
        for cell in range(2):
            next_row = start_row + 1
            next_cell = self.grid[next_row][start_col_two]
            next_cell.blocked = True
            start_row = next_row
        for cell in range(2):
            next_col = start_col_two + 1
            next_cell = self.grid[start_row][next_col]
            next_cell.blocked = True
            start_col_two = next_col

    def find_dead_end(self, row: int, col: int) -> tuple[int, int] | None:
        """finds the dead ends in the generated maze"""
        wall_count = 0
        cell = self.grid[row][col]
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

    def check_dead_end_neighbors(self, row: int,
                                 col: int) -> list[tuple[int, int]]:
        """finds neighboring cells connected
        to the current cell by closed walls"""
        curr_cell = self.grid[row][col]
        neighbors = self.check_neighbors(row, col)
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

    def dead_end_removal(self) -> None:
        """removes dead ends for imperfect maze"""
        dead_ends = []
        curr_row = 0
        for row in self.grid:
            curr_col = 0
            for cell in row:
                if self.find_dead_end(curr_row, curr_col) is not None:
                    dead_ends.append((curr_row, curr_col))
                curr_col += 1
            curr_row += 1
        for row in self.grid:
            for cell in row:
                cell.visited = False
        for curr_row, curr_col in dead_ends:
            if self.find_dead_end(curr_row, curr_col) is not None:
                neighbors = self.check_dead_end_neighbors(curr_row, curr_col)
                if neighbors != []:
                    neighbor = self.rng.choice(neighbors)
                    next_row, next_col = neighbor
                    self.wall_removal(curr_row, curr_col, next_row, next_col)
            else:
                continue

    def check_open_neighbors(self, row: int,
                             col: int) -> list[tuple[int, int]]:
        """checks the current cell's neighbors open walls"""
        curr_cell = self.grid[row][col]
        neighbors = self.check_neighbors(row, col)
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

    def find_path(self,
                  entry: tuple[int, int],
                  exit_point: tuple[int, int]
                  ) -> dict[tuple[int, int], tuple[int, int]]:
        """BFS algorithm for pathfinding"""
        for row in self.grid:
            for cell in row:
                cell.visited = False
        queue = []
        curr_row, curr_col = entry
        curr_cell = self.grid[curr_row][curr_col]
        curr_cell.visited = True
        queue.append(entry)
        previous = {}
        while queue != []:
            curr_row, curr_col = queue[0]
            if (curr_row, curr_col) == exit_point:
                break
            queue.pop(0)
            neighbors = self.check_open_neighbors(curr_row, curr_col)
            for neighbor in neighbors:
                next_row, next_col = neighbor
                next_cell = self.grid[next_row][next_col]
                if next_cell.visited is False:
                    next_cell.visited = True
                    queue.append((next_row, next_col))
                    previous.update({(next_row, next_col):
                                     (curr_row, curr_col)})
        return previous

    def final_path(self, path_coords: dict[tuple[int, int], tuple[int, int]],
                   entry: tuple[int, int],
                   exit_point: tuple[int, int]) -> list[tuple[int, int]]:
        """returns the final shortest path"""
        path = []
        curr_cell = exit_point
        while curr_cell != entry:
            path.append(curr_cell)
            curr_row, curr_col = curr_cell
            curr_cell = path_coords[curr_cell]
        path.append(entry)
        path.reverse()
        return path

    def path_to_coords(self, path: list[tuple[int, int]]) -> str:
        """converts the path coordinates to cardinal points for output file"""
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
