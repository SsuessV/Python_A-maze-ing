from D_maze_generator import Cell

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
    """Displays the generated maze(consisting of ceiling, pillar, floor) in ANSI escape code"""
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
    """Displays entry(E) and exit(X)"""

    if (row, col) == entry:
        return BOLD + GREEN + " E " + RESET

    elif (row, col) == exit_point:
        return BOLD + RED + " X " + RESET

    return "   "


def display_path(grid: list[list[Cell]],
                 path: list[tuple[int, int]]) -> None:

    for row, col in path:
        grid[row][col].path = True


def display_menu() -> str:
    """Displays menus from 1 to 4"""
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
