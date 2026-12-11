from D_maze_generator import Maze
from D_maze_pathfinder import path_to_coords

def create_output(entry, exit_point, grid, maze, output_file):
    hexa_list = []

    for row in grid:
        hex_value = ""
        for cell in row:
            hex_value += cell.hex_output()
        hex_value += "\n"
        hexa_list.append(hex_value)

    with open(output_file, "w") as file:
        file.writelines(hexa_list)
        file.write("\n")
        file.write(f"{entry[0]},{entry[1]}")
        file.write("\n")
        file.write(f"{exit_point[0]},{exit_point[1]}\n")
        file.write(f"{maze.path}\n")
    print(f"Maze successfully saved to {output_file}")
