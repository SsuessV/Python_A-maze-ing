def create_output(entry, exit_point, grid):
    hexa_list = []
    for row in grid:
        hex_value = ""
        for cell in row:
            hex_value += cell.hex_output()
        hex_value += "\n"
        hexa_list.append(hex_value)
    with open("maze.txt", "w") as file:
        file.writelines(hexa_list)
        file.write("\n")
        file.write(str(entry))
        file.write("\n")
        file.write(str(exit_point))
