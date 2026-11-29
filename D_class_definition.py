class Cell:
    def __init__(self) -> None:
        self.north = True
        self.east = True
        self.south = True
        self.west = True
        self.visited = False
        self.blocked = False
        #self.path = False

    def hex_output(self) -> str:
        value_north = 1
        value_east = 2
        value_south = 4
        value_west = 8
        total_value = 0
        if self.north is True:
            total_value += value_north
        if self.east is True:
            total_value += value_east
        if self.south is True:
            total_value += value_south
        if self.west is True:
            total_value += value_west
        return format(total_value, "X")