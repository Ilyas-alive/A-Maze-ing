*This project has been created as part of the 42 curriculum by <iel-ghan>, <zaben-da>*

# A-Maze-ing

## Description
We implemented a maze generator in Python that takes a configuration file, generates a maze, with a choice for it to be perfect (with a single path between entrance and exit),or not perfect (has more than one path between entrance and exit) and writes it to a file using a hexadecimal wall representation. You will also provide a visual representation of the maze and organize your code so that the generation logic can be reused later


## Instructions
## Makefile

#### Install dependencies

``` bash
make install
```

Installs the required development tools:

-   **flake8** -- Python style and linting checker\
-   **mypy** -- Static type checker for Python

------------------------------------------------------------------------

#### Run the program

``` bash
make run
```

Runs the maze generator using the provided configuration file.

Equivalent command:

``` bash
python3 a_maze_ing.py config.txt
```

------------------------------------------------------------------------

#### Run in debug mode

``` bash
make debug
```

Runs the program using Python's debugger.

Equivalent command:

``` bash
python3 -m pdb a_maze_ing.py config.txt
```

This allows stepping through the program, inspecting variables, and
debugging execution.

------------------------------------------------------------------------

#### Lint and type-check the code

``` bash
make lint
```

Runs:

-   `flake8 .` to check code style
-   `mypy .` with strict checking options

------------------------------------------------------------------------

#### Clean generated files

``` bash
make clean
```

Removes cache and build artifacts:

-   `__pycache__/`
-   `.mypy_cache/`
-   `dist/`
-   `build/`
-   `*.egg-info/`

------------------------------------------------------------------------

#### Build the project

``` bash
make build
```

Builds the Python package and generates a `.whl` file.

Steps performed:

1.  Installs the `build` module
2.  Runs the Python build system
3.  Copies the generated wheel to the project root

### Usage
```
python3 a_maze_ing.py config.txt
```

- The maze is saved to `maze.txt`.
- Entrance (`EN`) and exit (`EX`) are marked.

**Enter interactive mode:**

```
Enter interactive mode? (y/n): y
```

**Interactive commands:**

* `[r]` – Regenerate a new maze (with a random seed)
* `[p]` – Show the shortest path from entrance to exit
* `[c]` – Change wall color
* `[q]` – Quit interactive mode

## Configuration File Structure
an example of configuration file looks like this:
```
WIDTH=15
HEIGHT=15
ENTRY=0,0
EXIT=8,10
OUTPUT_FILE=maze.txt
PERFECT=False
SEED=2
```
Each line contains a `KEY=VALUE` pair defining parameters used for maze generation.

**WIDTH** — Number of cells in the horizontal direction of the maze.

**HEIGHT** — Number of cells in the vertical direction of the maze.

**ENTRY** — Coordinates `(x,y)` representing the maze entrance cell.

**EXIT** — Coordinates `(x,y)` representing the maze exit cell.

**OUTPUT_FILE** — Name of the file where the generated maze will be saved.

**PERFECT** — Determines whether the maze is perfect (only one path between entry and exit).

**SEED** — Random seed used to make maze generation reproducible.

## Maze Generation Algorithm

### Algorithm Chosen
We used Depth-First Search (DFS) for generating the maze and Breadth-First Search (BFS) for giving the shortest path from the entrance to the exit

**Depth-First Search (DFS):**
DFS explores as far as possible along one branch before backtracking.
It uses a stack or recursion to keep track of cells to visit next.
Each step moves to an unvisited neighbor until no options remain.
When a dead end is reached, it backtracks to the previous cell.
This creates long corridors and a deep traversal structure in the grid.


**Breadth-First Search (BFS):**
BFS explores all cells within the same distance from the starting point before moving to cells that are farther away.
It uses a queue to keep track of which cells to visit next.
The distance is incremented each time the algorithm moves outward.
This systematic expansion continues until the exit is reached.
Because of this, BFS produces the **shortest possible path** in terms of steps through the maze.

### Why This Algorithm

DFS is used for maze generation because it efficiently creates a perfect maze with long, winding corridors while preventing large gaps or empty areas. Its recursive backtracking naturally handles dead ends and ensures every cell is reachable, producing a fully connected maze.

BFS is used for pathfinding because it systematically explores all cells at increasing distances from the start, guaranteeing the shortest path to the exit. Its layer-by-layer traversal ensures minimal steps and avoids unnecessary detours.

## Code Reusability

Several parts of the project were designed in a modular way so they can be reused in other programs.

**Maze Generation Logic (`maze_generator.py`)**  
The `MazeGenerator` class is fully reusable and independent from the rest of the program. It handles the creation of the maze grid, the DFS-based generation algorithm, optional loop creation, and the internal wall representation using hexadecimal values. Because it only depends on basic parameters such as width, height, seed, and entry/exit positions, it can easily be reused in other projects such as games, simulations, or visualization tools that require maze structures.

**Pathfinding Algorithm (`find_path.py`)**  
The `find_path` function implements a BFS traversal to determine the shortest path between two points in the maze. Since it only requires the maze grid and coordinates, it can be reused for any grid-based pathfinding problem where movement constraints are represented similarly.

**Configuration Parsing (`parsing.py`)**  
The configuration reader and parser are separated into reusable functions (`read_config` and `parse_config`). These functions provide a simple way to load structured configuration data from text files, validate inputs, and convert them into usable program parameters. This approach can be reused in other projects that require configuration-based execution.

**File Output for Reusability**  
The program exports the generated maze into a file named `maze.txt`. This file contains the hexadecimal representation of the maze grid, along with the entry and exit coordinates and the computed path. By storing the maze in this format, the maze can be reused outside the program for visualization tools, analysis scripts, or other applications without needing to regenerate it.

**Modular Program Structure**  
The main script (`a_maze_ing.py`) acts primarily as a coordinator between modules: configuration parsing, maze generation, pathfinding, and optional interactive visualization. Because these components are separated, they can be easily extracted and reused independently in other projects.

## Resources

- https://jrsinclair.com/articles/2025/rendering-mazes-on-the-web/#unicode-rendering
- https://www.youtube.com/watch?v=PMMc4VsIacU&t=371s&pp=ygUDZGZz
- https://www.youtube.com/watch?v=s-CYnVz-uh4&pp=ygUDYmZz
- https://www.youtube.com/watch?v=pcKY4hjDrxk&pp=ygUDYmZz
- https://www.geeksforgeeks.org/dsa/depth-first-search-or-dfs-for-a-graph/
- https://www.geeksforgeeks.org/dsa/breadth-first-search-or-bfs-for-a-graph/


## Team and project management

### Team roles

- *zaben-da*: maze generation, parsing, cleaning the code and error handling

- *iel-ghan*: maze solving, visual representation and writing README file

### How the project envolved

- Initially, we tried using DFS for pathfinding in the maze, but we realized it often produced longer, winding paths that were not optimal. After researching alternatives, we decided to implement BFS, which allowed us to systematically explore the maze and always find the shortest path from entrance to exit.

- For displaying the maze, we first attempted to draw it using vertex characters such as ┼, ┬, └, etc. However, this approach did not render consistently and was difficult to align. We then switched to using walls (██) and spaces, doubling each wall character to maintain a square shaped maze, which produced a clear and visually consistent representation in the terminal.# Project Management

### What worked well and what could be improved

**What Worked:** Interactive maze generation, configurable settings, reproducible mazes with seeds, pathfinding, and the 42 pattern.

**Improvements:** Always-random maze option, better error messages, support for larger mazes, clearer code structure, and more flexible config parsing.

### Have you used any specific tools? Which ones?

The project uses Python’s standard library (random, sys) for maze generation and command-line handling.
It also uses custom modules (maze_generator.py, find_path.py, parsing.py, maze_interactive.py) for structure and functionality.

## AI Usage

AI was used to understand maze generation and pathfinding algorithms, research educational articles and videos, and explore options for visually displaying the maze.
