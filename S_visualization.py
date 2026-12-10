from D_maze_generator import Cell


def display_maze(grid: list[list[Cell]], width: int, height: int) -> None:
    for row in range(height):
        # Print north walls
        top = ""
        for col in range(width):
            cell = grid[row][col]
            top += "+---" if cell.north else "+   "
        print(top + "+")

        # Print west/east walls
        middle = ""
        for col in range(width):
            cell = grid[row][col]
            middle += "|" if cell.west else " "
            middle += "###" if cell.blocked else "   "

        middle += "|" if grid[row][width - 1].east else " "
        print(middle)

    # Print bottom walls
    bottom = ""
    for col in range(width):
        cell = grid[height - 1][col]
        bottom += "+---" if cell.south else "+   "
    print(bottom + "+")


def display_menu() -> str:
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
