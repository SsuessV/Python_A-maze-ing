import sys
from mazegen import MazeGenerator
from D_maze_output import create_output
from S_visualization import (
                            display_maze,
                            display_menu,
                            wall_colors,
                            display_path
                            )
from S_config_parser import parse_config
from pydantic import ValidationError


def main() -> None:
    """Runs the maze program.

    Reads the configuration file, creates and generates a maze,
    calculates the shortest path, and displays the maze.

    Allows the user to regenerate the maze, show or hide the
    shortest path, change wall colors, or quit the program.

    Finally, writes the maze information to the output file.
    """
    color_index = 0
    config = parse_config("config.txt")
    width = config.WIDTH
    height = config.HEIGHT
    entry = config.ENTRY
    exit_point = config.EXIT
    perfect = config.PERFECT
    seed = config.SEED
    maze = MazeGenerator(width, height, perfect, seed)

    maze.generate()
    start_row, start_col = entry
    end_row, end_col = exit_point
    start_cell = maze.grid[start_row][start_col]
    end_cell = maze.grid[end_row][end_col]
    if start_cell.blocked is True:
        raise Exception("The entry chosen is blocked - reason: 42 symbol\n"
                        "Pick other entry coordinates.")
    if end_cell.blocked is True:
        raise Exception("The exit chosen is blocked - reason: 42 symbol\n"
                        "Pick other exit coordinates.")
    else:
        maze.solution(entry, exit_point)
        display_path(maze.grid, maze.path)

    show_path = False

    while True:
        display_maze(maze.grid, width, height,
                     wall_colors[color_index],
                     entry, exit_point, show_path)
        user_choice = display_menu()

        if user_choice == "1":
            maze.generate()
            maze.solution(entry, exit_point)
            display_path(maze.grid, maze.path)

        elif user_choice == "2":
            show_path = not show_path

        elif user_choice == "3":
            color_index = (color_index + 1) % len(wall_colors)

        elif user_choice == "4":
            break

    print(".\n.\n.\nProgram terminated.")
    create_output(config.ENTRY, config.EXIT, maze, config.OUTPUT_FILE)


if __name__ == "__main__":
    try:
        if len(sys.argv) != 2:
            raise ValueError("Usage: python a_maze_ing.py config_file.txt")
        main()

    except ValidationError as e:
        print(f"Configuration error: {e}")
        for error in e.errors():
            print(f"- {error['msg']}")

    except ValueError as e:
        print(f"Configuration error: {e}")

    except KeyboardInterrupt:
        print("\n============================")
        print("Program interrupted by user.")

    except EOFError:
        print("\n=================================")
        print("Input closed. Program terminated.")

    except Exception as e:
        print(e)
