#look into curses module
import curses

#made by chatgpt for visualization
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