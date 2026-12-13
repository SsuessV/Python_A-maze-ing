from mazegen.D_maze_generator import Cell

RESET = "\033[0m"
BOLD = "\033[1m"
CYAN = "\033[38;2;64;220;230m"

WHITE = "\033[37m"
PINK = "\033[38;2;244;167;185m"
LAVENDER = "\033[38;2;200;162;200m"
MINT = "\033[38;2;168;220;203m"
BABY_BLUE = "\033[38;2;167;199;231m"
PEACH = "\033[38;2;255;209;169m"
YELLOW = "\033[38;2;246;231;168m"

GREEN = "\033[38;2;152;210;170m"
RED = "\033[38;2;235;153;153m"

wall_colors = [WHITE, PINK, LAVENDER, MINT, BABY_BLUE, PEACH, YELLOW]


def display_maze(grid: list[list[Cell]],
                 width: int, height: int,
                 wall_colors: str,
                 entry: tuple[int, int],
                 exit_point: tuple[int, int],
                 show_path: bool = False) -> None:
    """Display the generated maze using ANSI escape codes.

    Render the maze using ceilings, pillars, and floors.
    Display entry and exit points, blocked cells, and optionally
    the shortest path.

    Args:
        grid: Two-dimensional list containing the maze cells.
        width: Width of the maze.
        height: Height of the maze.
        wall_colors: ANSI escape code used to color the maze walls.
        entry: Row and column coordinates of the entry point.
        exit_point: Row and column coordinates of the exit point.
        show_path: Whether to display the shortest path. Defaults to False.

    Returns:
        None.
    """
    for row in range(height):
        ceiling = wall_colors + "+" + RESET
        pillar = ""
        floor = wall_colors + "+" + RESET

        for col, cell in enumerate(grid[row]):
            if cell.north:
                ceiling += wall_colors + "---" + RESET
            else:
                ceiling += "   "
            ceiling += wall_colors + "+" + RESET

            if cell.west:
                pillar += wall_colors + "|" + RESET
            else:
                pillar += " "

            entry_exit = display_ent_exit_point(row, col, entry, exit_point)

            if entry_exit != "   ":
                pillar += entry_exit
        
            elif cell.blocked:
                pillar += BOLD + LAVENDER + "###" + RESET
    
            elif show_path and cell.path:
                pillar += BOLD + CYAN + " * " + RESET

            else:
                pillar += "   "

            if cell.south:
                floor += wall_colors + "---" + RESET
            else:
                floor += "   "
            floor += wall_colors + "+" + RESET

        if grid[row][width - 1].east:
            pillar += wall_colors + "|" + RESET
        else:
            pillar += " "

        print(ceiling)
        print(pillar)

        if row == height - 1:
            print(floor)


def display_ent_exit_point(row: int, col: int,
                           entry: tuple[int, int],
                           exit_point: tuple[int, int]) -> str:
    """Return the colored symbol for the entry or exit point.

    Compare the current cell coordinates with the entry and exit
    coordinates and return the corresponding colored symbol.

    Args:
        row: Current row index of the cell.
        col: Current column index of the cell.
        entry: Row and column coordinates of the entry point.
        exit_point: Row and column coordinates of the exit point.

    Returns:
        A colored 'E' for the entry, a colored 'X' for the exit,
        or three spaces if the cell is neither.
    """

    if (row, col) == entry:
        return BOLD + GREEN + " E " + RESET

    elif (row, col) == exit_point:
        return BOLD + RED + " X " + RESET

    return "   "


def display_path(grid: list[list[Cell]],
                 path: list[tuple[int, int]]) -> None:
    """Mark the shortest path in the maze grid.

    Iterate through the path coordinates and mark each corresponding
    cell as part of the shortest path.

    Args:
        grid: Two-dimensional list containing the maze cells.
        path: List of row and column coordinates forming the path.

    Returns:
        None.
    """

    for row, col in path:
        grid[row][col].path = True


def display_menu() -> str:
    """Display the menu and return the user's valid choice.

    Repeatedly display the available menu options until the user
    enters a valid choice between 1 and 4.

    Returns:
        The user's selected menu option as a string.
    """
    while True:
        print("\n1. Re-generate a new maze")
        print("2. Show / Hide the shortest path")
        print("3. Change maze wall colors")
        print("4. Quit")

        choice = input("Choose an option (1-4): ")

        if choice in ("1", "2", "3", "4"):
            return choice

        print("\n=====================================================")
        print("Invalid choice. Please enter a number between 1 and 4.")


if __name__ == "__main__":
    display_menu()
