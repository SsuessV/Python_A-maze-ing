*This project has been created as part of the 42 curriculum by drcalore, suyoun.*

# A-Maze-ing

## Description

**A-Maze-ing** is a maze generation project from the 42 curriculum, completed as a two-person group project.

The **objective** is to generate a maze based on user-defined configuration parameters, find the shortest path between the entry and exit, and export the resulting maze into a specified output file.

The program reads and validates a configuration file containing the maze dimensions, entry and exit coordinates, output filename, and generation mode.

The project focuses on algorithm design, object-oriented programming, file parsing, graph traversal, pathfinding, and hexadecimal encoding.

## Contributors

This project was developed by:

- Drucilla Calore (drcalore)
  - Designed and implemented the Cell class and maze data representation.
  - Implemented two-dimensional grid initialization.
  - Developed the maze-generation algorithms (Growing Tree), BFS pathfinding algorithm and cell connectivity logic.
  - Implemented hexadecimal encoding and maze output generation.
  - Performed testing, debugging, and integration.

- Su Jung Youn (suyoun)
  - Implemented configuration file parsing, data type conversion, and input validation using pydantic.
  - Worked on maze visualization and user interaction.
  - Integrated the configuration parser with the maze-generation logic.
  - Contributed to merging both parts into the final program.
  - Wrote and maintained the README, Makefile, LICENSE documentation with AI assistance.
  - Performed testing, debugging, and integration.

---

## Instructions

### Compilation

**Install dependencies**  
To install the required dependencies listed in requirements.txt, run:

```bash
make install
```

**Run the project**  
To execute the maze generator, run:

```bash
make run
```

**Debug the project**  
To launch the Python debugger (pdb) and debug the maze generator, run:

```bash
make debug
```

**Run code quality checks**  
To check code style using Flake8 and type consistency using Mypy, run:

```bash
make lint
```

To run stricter code quality and type checks using Flake8 and Mypy's strict mode, run:

```bash
make lint-strict
```

**Clean generated files**  
To remove Python cache directories (__pycache__) and the Mypy cache (.mypy_cache), run:

```bash
make clean
```

### Usage

Run the maze generator by providing a configuration file:

```bash
python3 maze_generator.py config.txt
```

The program reads the configuration file, validates the parameters, generates the maze, calculates the shortest path, and writes the resulting maze to the specified output file.

### Configuration File

The configuration file defines the parameters used for maze generation.

Each parameter follows the format:

```text
KEY=VALUE
```

Example:

```text
# Maze dimensions
WIDTH=10
HEIGHT=8

# Entry and exit coordinates
ENTRY=0,0
EXIT=9,7

# Output filename
OUTPUT_FILE=maze.txt

# Generation mode
PERFECT=True

# Custom seed
SEED=42

Note: Only the configuration keys listed above are accepted.  
Any additional or unsupported keys will be rejected during configuration validation.
```

The configuration parameters are:

| Parameter | Description | Example |
|---|---|---|
| WIDTH | Number of columns in the maze | 10 |
| HEIGHT | Number of rows in the maze | 8 |
| ENTRY | Starting coordinates | 0,0 |
| EXIT | Ending coordinates | 9,7 |
| OUTPUT_FILE | Name of the output file | maze.txt |
| PERFECT | Determines whether the maze is perfect | True |
| SEED | allows a maze to be reproduced | 42 |

The parser reads the configuration file and converts the values into the appropriate Python data types.

For example:
- `WIDTH` and `HEIGHT` are converted into integers.
- `ENTRY` and `EXIT` are converted into coordinate tuples.
- `PERFECT` is converted into a boolean.
- `SEED` is converted into an integer.

The parser also validates the configuration to ensure that the required parameters are present and that the provided values are valid.

### Maze Output

The generated maze is saved to the output file.

Each cell is represented by a hexadecimal character encoding the state of its four walls.

The output also contains:
- The hexadecimal representation of the maze.
- The entry coordinates.
- The exit coordinates.
- The shortest path represented using directional characters.

---

## Resources

### References

- 42 A-Maze-ing project subject and evaluation guidelines.
- Python official documentation: https://docs.python.org/3/
- Python documentation on classes and objects: https://docs.python.org/3/tutorial/classes.html
- Python documentation on file handling: https://docs.python.org/3/tutorial/inputoutput.html
- Python documentation on random numbers: https://docs.python.org/3/library/random.html
- Python documentation on `collections.deque`: https://docs.python.org/3/library/collections.html
- Tutorials and explanations about Depth-First Search (DFS), Breadth-First Search (BFS), and maze generation algorithms.
- Growing Tree Algorithm: https://weblog.jamisbuck.org/2011/1/27/maze-generation-growing-tree-algorithm# 
- Python module09 project from 42 curriculum for understanding pydantic library and its usage and syntax.
- Assistance and discussions with other 42 students.

### AI Usage

AI tools such as ChatGPT were used as learning and review aids during the development of this project.

They were used to:
- Explain Python concepts, including classes, objects, lists, and file handling.
- Clarify configuration parsing and input validation.
- Discuss maze generation algorithms and cell connectivity.
- Explain graph traversal and shortest path algorithms.
- Understand hexadecimal representation.
- Review implementation approaches and help identify potential edge cases.
- Assist with debugging and understanding error messages.
- Help structure and refine the project documentation (README).

All AI-generated suggestions were reviewed and adapted by the authors. The final implementation was tested and validated by the team.

---

## Algorithm and Data Structure Choices

### Maze Generation Algorithm

We are implementing one maze generation algorithm: **Growing Tree**.

The Growing Tree algorithm generates a maze by maintaining a list of active cells.

1. Start with the entry cell and mark it as visited.
2. Add the entry cell to the active list.
3. Select a cell from the active list.
4. Find its unvisited neighboring cells.
5. If unvisited neighbors exist, randomly select one.
6. Open the wall between the current cell and the selected neighbor.
7. Mark the selected cell as visited and add it to the active list.
8. If no unvisited neighbors exist, remove the current cell from the active list.
9. Repeat until the active list is empty.

The way cells are selected from the active list influences the structure of the generated maze.

### Perfect and Non-Perfect Mazes

A **perfect maze** is a maze in which:
- Every cell is reachable.
- There is exactly one possible path between any two cells.
- No loops exist.

A **non-perfect maze** allows additional connections between cells, creating loops and alternative routes.

The `PERFECT` configuration parameter determines which type of maze is generated.

### Shortest Path Algorithm

**Breadth-First Search (BFS)**

The Breadth-First Search (BFS) algorithm finds the shortest path through a maze by exploring accessible neighboring cells level by level.

1. Start at the entry cell and mark it as visited.
2. Add the entry cell to a queue.
3. Remove the first cell from the queue.
4. Find its accessible neighboring cells (open walls only).
5. For each unvisited neighbor, mark it as visited.
6. Add the neighbor to the queue and store its predecessor.
7. Repeat until the exit is reached or the queue is empty.
8. Trace backwards from the exit using the predecessor dictionary.
9. Reverse the resulting path to obtain the shortest route from entry to exit.

### Data Structures

**Two-dimensional list**

A nested list is used to represent the maze grid.

The outer list represents rows, while each inner list contains the cells belonging to that row.

This structure allows cells to be accessed using their coordinates:

```python
maze[y][x]
```

**Cell class**

A `Cell` class represents an individual maze cell.

Each instance stores the state of its four walls and its visitation status.

Using a class allows each cell to maintain its own independent state and makes the maze easier to manage.

**Active List**

The Growing Tree algorithm uses an active list to keep track of cells that can still be expanded.

**Queue**

A queue is used during BFS to process cells in first-in, first-out order.

This ensures that cells are explored level by level when searching for the shortest path.

**Hexadecimal representation**

Each cell's four wall states are encoded into four bits.

The resulting binary value is converted into a hexadecimal character.

Four bits provide 16 possible combinations, meaning one hexadecimal character is sufficient to represent all possible wall configurations of a cell.

---

## Maze Generator Package (`mazegen`)

`mazegen` is a reusable Python package for generating customizable mazes. It allows developers to create customizable mazes by specifying their dimensions and whether the maze should be perfect (one possible path) or imperfect (several possible paths).

## Features

- **Maze Generation:** Creates perfect or imperfect mazes using the Growing Tree algorithm.
- **Cell Structure:** Represents the maze as a grid of `Cell` objects with wall and state attributes.
- **Hexadecimal Output:** Converts cell wall configurations into hexadecimal characters.
- **Pathfinding:** Uses Breadth-First Search (BFS) to calculate the shortest path between an entry and an exit.
- **42 Generation:** Places the number 42 at the center of sufficiently large mazes.

## Installation

Install the package using pip:

```bash
pip install mazegen-generator
```

Alternatively, install from a locally built wheel:

```bash
pip install ./mazegen-generator-1.0.0-py3-none-any.whl
```

## Usage

Import the `MazeGenerator` class:

```python
from mazegen import MazeGenerator
```

Create and generate a maze by specifying its width, height, and generation mode:

```python
maze = MazeGenerator(10, 10, True)

maze.generate()
```

Calculate the shortest path by providing entry and exit coordinates:

```python
entry = (0, 1)
exit_point = (9, 8)

maze.solution(entry, exit_point)

print(maze.path)
```

Access the generated maze through `maze.grid` and its solution through `maze.path`.

---

## Notes

This project focuses on:

- Designing and implementing maze generation algorithms.
- Understanding object-oriented programming through classes and objects.
- Representing a maze using a two-dimensional data structure.
- Parsing and validating configuration files.
- Understanding graph traversal using DFS and BFS.
- Implementing backtracking to generate connected mazes.
- Finding the shortest path between two coordinates.
- Understanding binary and hexadecimal representations.
- Using bitwise operations to encode wall information.
- Reading from and writing to files.
- Working collaboratively using Git and GitHub.
- Testing, debugging, and integrating different components of a group project.

---

## License

This project is distributed under the MIT License, which permits reuse, modification, and redistribution, including commercial use, provided that the original copyright and license notices are retained.

Refer to the LICENSE.md for the full license text.
