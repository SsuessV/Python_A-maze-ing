from mazegen.D_maze_generator import MazeGenerator
from D_maze_output import create_output
from D_maze_generator import Maze, generate_new_maze
from D_maze_pathfinder import find_path, final_path, path_to_coords
from S_visualization import display_maze, display_menu, wall_colors, display_path
from S_config_parser import parse_config
from pydantic import ValidationError


def main():
    color_index = 0
    config = parse_config("config.txt")
    width = config.WIDTH
    height = config.HEIGHT
    entry = config.ENTRY
    exit_point = config.EXIT
    maze = Maze()

    grid = generate_new_maze(config)
    path_coords = find_path(width, height, grid, entry, exit_point)
    shortest_path = final_path(path_coords, entry, exit_point, grid)
    maze.path = path_to_coords(shortest_path)
    display_path(grid, shortest_path)
    show_path = False

    while True:
        display_maze(maze.grid, width, height,
                     wall_colors[color_index],
                     entry, exit_point, show_path)
        user_choice = display_menu()

        if user_choice == "1":
            grid = maze.generate()

            path_coords = find_path(width, height, grid, entry, exit_point)
            shortest_path = final_path(path_coords, entry, exit_point, grid)

            maze.path = path_to_coords(shortest_path)
            display_path(grid, shortest_path)

            show_path = False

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
