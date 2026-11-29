def forty_two(grid: list[list[Cell]]) -> None:
    if height < 9 or width < 9:
        print("[WARNING] The given dimensions are too small "
              "to add the number '42' in the middle of the maze.")
        return
    start_row = int((height - 5) / 2)
    start_col_four = int((width - 7) / 2)
    start_col_two = start_col_four + 4
    start_cell_four = grid[start_row][start_col_four]
    start_cell_four.blocked = True
    start_cell_two = grid[start_row][start_col_two]
    start_cell_two.blocked = True
    for cell in range(2):
        next_row = start_row + 1
        next_cell = grid[next_row][start_col_four]
        next_cell.blocked = True
        start_row = next_row
    for cell in range(2):
        next_col = start_col_four + 1
        next_cell = grid[start_row][next_col]
        next_cell.blocked = True
        start_col_four = next_col
    start_row = int((height - 5) / 2)
    start_col_four = int((width - 7) / 2) + 2
    start_cell_four = grid[start_row][start_col_four]
    start_cell_four.blocked = True
    for cell in range(4):
        next_row = start_row + 1
        next_cell = grid[next_row][start_col_four]
        next_cell.blocked = True        
        start_row = next_row
    start_row = int((height - 5) / 2)
    for cell in range(2):
        next_col = start_col_two + 1
        next_cell = grid[start_row][next_col]
        next_cell.blocked = True
        start_col_two = next_col
    for cell in range(2):
        next_row = start_row + 1
        next_cell = grid[next_row][start_col_two]
        next_cell.blocked = True
        start_row = next_row
    for cell in range(2):
        next_col = start_col_two - 1
        next_cell = grid[start_row][next_col]
        next_cell.blocked = True
        start_col_two = next_col
    for cell in range(2):
        next_row = start_row + 1
        next_cell = grid[next_row][start_col_two]
        next_cell.blocked = True        
        start_row = next_row
    for cell in range(2):
        next_col = start_col_two + 1
        next_cell = grid[start_row][next_col]
        next_cell.blocked = True
        start_col_two = next_col


def create_output(entry, exit_point, grid, output_file):
    hexa_list = []
    for row in grid:
        hex_value = ""
        for cell in row:
            hex_value += cell.hex_output()
        hex_value += "\n"
        hexa_list.append(hex_value)
    with open(output_file, "w") as file:#change this so that my part is connected with this
        file.writelines(hexa_list)
        file.write("\n")
        file.write(str(entry))
        file.write("\n")
        file.write(str(exit_point))
