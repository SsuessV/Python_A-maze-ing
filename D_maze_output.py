from mazegen import MazeGenerator


def create_output(entry: tuple[int, int],
                  exit_point: tuple[int, int],
                  maze: MazeGenerator, output_file: str) -> None:
    """outputs the maze's data into the user's chosen file"""
    hexa_list = []

    for row in maze.grid:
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
