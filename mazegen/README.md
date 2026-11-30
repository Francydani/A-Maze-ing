*This project has been created as part of the 42 curriculum by patperez, francysa.*

<h1 align="center">  ✨ Maze Generator ✨  </h1>

## **Description**

The **Maze Generator** module contains the necessary tools to instantiate a maze object, solve it, and save it. It builds the grid and constructs the maze in it, so that the object is ready for rendering at a later point.

## **Instructions**

The `MazeGenerator()` Class constructor takes a dictionary of key-value pairs, in which keys are `str` and values are `Any`. This dictionary contains the details of the maze to be built (such as height, width, entry point, etc). The formatting of this configuration must be previously parsed for correct construction of the object.

### Maze configuration details:
| Key | Mandatory | Type | Description and validation rules |
| :--- | :---: | :--- | :--- |
| **`WIDTH`** | Yes | `int` | Total width of the maze in cells. Must be `>= 2` or `<= 50`. |
| **`HEIGHT`** | Yes | `int` | Total height of the maze in cells. Must be `>= 1` or `<= 20`. |
| **`ENTRY`** | Yes | `x,y` | Entry coordinates within the maze limits. Can't coincide with `EXIT`. |
| **`EXIT`** | Yes | `x,y` | Exit coordinates within maze limits. Can't coincide with `ENTRY`. |
| **`OUTPUT_FILE`** | Yes | `str` | Path or file name where the maze will be saved in hexadecimal notation. Cannot be empty. |
| **`PERFECT`** | Yes | `bool` | Generation mode (`True`: single path without loops; `False`: playable Pac-man style board with multiple routes). Only admits `True` or `False`. |
| **`SEED`** | No | `int` | Seed to reproduce the same patterns within random generations. Optional. If ommitted, it generates randomly. |

### Example of configuration file:
```ini
WIDTH=20
HEIGHT=15
ENTRY=0,0
EXIT=19,14
OUTPUT_FILE=maze.txt
PERFECT=True
```

### Example of object instantiation:
```
generator = MazeGenerator(dictionary)
```
### Class methods:
The methods contained within the `MazeGenerator()` class can be called separately, but they must be in order for the correct construction of the maze. For this purpose, one of the class methods (`maze_maker()`) calls all others in the order required:
```
generator.maze_maker()
```
`maze_maker()` takes into account whether the PERFECT flag exists or not.

The MazeGenerator() class methods are as follows:

* `create_grid()`: creates the initial grid.
* `forty_two()`: blocks the '42' pattern inside the grid.
* `carve_maze()`: throws grid walls to create the maze corridors by using DFS.
* `carve_pacman()`: opens walls to create the Pac-man board by using auxiliary methods (following) to verify available walls.
* `preserve_corners()`: ensures open corners for the Pac-man board.
* `throw_walls()`: eliminates verified and accepted walls.
* `fortytwo_deadend()`: prevents walls belonging to the '42' pattern from being thrown down.
* `three_by_three()`: checks for potential forbidden 3x3 corridors.
* `verify_boundaries()`: ensures walls examined are within boundaries and are not part of the external boundaries.

### Maze solution:
The file `solve_maze.py`contains the function `solve_maze()`, which takes as arguments the grid and the entry and exit points. This function finds and saves the solution to the maze.

### Saving the maze:
The file `save_maze.py` contains the function `save_maze()`, which takes as arguments the generated maze's output file, grid, entry and exit points, and solution path. This function preserves the maze with its details.
