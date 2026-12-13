# Maze Generator Package (`mazegen`)

## 1. Overview

`mazegen` is a reusable Python module that provides a the Growing Tree maze generation algorithm.

It allows developers to create customizable mazes by specifying their dimensions and whether the maze should be perfect (one possible path) or imperfect (several possible paths).

The generated maze is represented as a two-dimensional grid of `Cell` objects. Each cell stores information about its walls and state.

The module also provides functionality to calculate the shortest path between an entry point and an exit point using Breadth-First Search (BFS).

The module can be used with any visualization method of your choice.

## 2. Installation

Install the package using pip:

```bash
pip install mazegen-generator
```

Alternatively, install the package from a locally built wheel:

```bash
pip install ./mazegen-generator-1.0.0-py3-none-any.whl
```

## 3. Importing the Package

Import the `MazeGenerator` class:

```python
from mazegen import MazeGenerator
```

## 4. Creating a Maze

To create a maze, instantiate the `MazeGenerator` class.

The constructor accepts three parameters:

| Parameter | Type | Description |
|---|---|---|
| `width` | `int` | Number of columns in the maze. |
| `height` | `int` | Number of rows in the maze. |
| `perfect` | `bool` | Determines whether a perfect or imperfect maze is generated. |

### Basic example

The `generate()` method initializes the grid and generates the maze.

The maze dimensions and generation mode can be customized when creating the generator.

```python
from mazegen import MazeGenerator

maze = MazeGenerator(10, 10, True)

maze.generate()
```

This creates a perfect maze with 10 columns and 10 rows.

The generator uses Python's `random` module to make random choices during maze generation. The current implementation does not support a custom random seed parameter.

When the dimensions are at least 9 × 9, the generator also creates the number 42 in the middle of the maze. For smaller dimensions, a warning is displayed and the number is not added.

### Perfect and imperfect mazes

- `perfect=True`: Generates a perfect maze, where there is exactly one path between any two accessible cells.
- `perfect=False`: Generates an imperfect maze by removing selected dead ends.

## 6. Accessing the Generated Structure

The generated maze is stored in the `grid` attribute.

The grid is a two-dimensional list of `Cell` objects.

Each cell contains the following attributes:

| Attribute | Type | Description |
|---|---|---|
| `north` | `bool` | Indicates whether the northern wall is closed. |
| `east` | `bool` | Indicates whether the eastern wall is closed. |
| `south` | `bool` | Indicates whether the southern wall is closed. |
| `west` | `bool` | Indicates whether the western wall is closed. |
| `visited` | `bool` | Indicates whether the cell has been visited during generation or pathfinding. |
| `blocked` | `bool` | Indicates whether the cell is blocked. |
| `path` | `bool` | Indicates whether the cell belongs to the solution path. |

A value of `True` means the wall is closed, while `False` means the wall is open.

The `Cell` class also provides a `hex_output()` method that returns the cell's wall configuration as a hexadecimal character.

## 7. Accessing the Solution

The generator provides a `solution()` method that calculates the shortest path between two coordinates.

It accepts two parameters:

| Parameter | Type | Description |
|---|---|---|
| `entry` | `tuple[int, int]` | Starting coordinates `(row, column)`. |
| `exit_point` | `tuple[int, int]` | Destination coordinates `(row, column)`. |

The method uses Breadth-First Search (BFS) to find the shortest path through the maze.

The resulting solution is stored in the `path` attribute as a string of directional letters.

The directions are represented as follows:

- `N`: North
- `E`: East
- `S`: South
- `W`: West

### Example

```python
entry = (0, 1)
exit_point = (9, 8)

maze.solution(entry, exit_point)

print(maze.path)
```

The `path` attribute contains the sequence of movements required to travel from the entry to the exit.

## 8. Complete Usage Example

The following example demonstrates how to create a maze, generate it, calculate its shortest path and access its structure.

from mazegen import MazeGenerator

# Create the maze generator
maze = MazeGenerator(10, 10, True)

# Generate the maze
maze.generate()

# Define entry and exit coordinates
entry = (0, 1)
exit_point = (9, 8)

# Calculate the shortest path
maze.solution(entry, exit_point)

# Access the generated grid
grid = maze.grid

# Access the solution
solution = maze.path

## 9. License

This package is distributed under the MIT License.

See LICENSE.md for the complete license terms.
