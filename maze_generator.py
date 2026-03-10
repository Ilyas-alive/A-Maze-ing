import random


class MazeGenerator:
    def __init__(self, width: int, height: int, seed: int, constant: bool):
        self.width = width
        self.height = height
        if not constant:
            seed = random.randint(1, 100000)
        self.seed = seed
        random.seed(seed)
        self.entry = (0, 0)
        self.exit = (width - 1, height - 1)

    def set_entry_exit(self, entry: tuple, exit: tuple) -> None:
        self.entry = entry
        self.exit = exit

    def generate(self, perfect: bool = True) -> list:

        self.grid = [[15] * self.width for _ in range(self.height)]
        pattern_cells = self.add_42_pattern()
        visited = set()
        visited.update(pattern_cells)

        def carve(x: int, y: int) -> None:
            visited.add((x, y))

            moves = [
                    (0, -1, 1, 4),
                    (1, 0, 2, 8),
                    (0, 1, 4, 1),
                    (-1, 0, 8, 2)
            ]

            random.shuffle(moves)

            for dx, dy, wall_bit, opposite_bit in moves:
                nx, ny = x + dx, y + dy

                if (0 <= nx < self.width and
                        0 <= ny < self.height and
                        (nx, ny) not in visited):

                    self.grid[y][x] &= ~wall_bit
                    self.grid[ny][nx] &= ~opposite_bit

                    carve(nx, ny)

        try:
            carve(*self.entry)
        except RecursionError:
            raise ValueError(
                    f"Maze too large ({self.width}x{self.height}) "
                    f"for recursion generation"
                    f", Please use a small maze (max ~30x30)"
            )

        if not perfect:
            print(f"DEBUG: (perfect={perfect})")
            self._break_walls()

        self._refill_42(pattern_cells)
        self._enter_exit_in_42(pattern_cells)

        return self.grid

    def _break_walls(self, num_loops: int = 3) -> None:

        counter = 0
        num_loops = self.width + self.height - 3
        while counter < num_loops:
            x = random.randint(0, self.width - 1)
            y = random.randint(0, self.height - 1)

            walls = [
                    (0, -1, 1, 4),
                    (1, 0, 2, 8),
                    (0, 1, 4, 1),
                    (-1, 0, 8, 2)
            ]

            dx, dy, wall_bit, opposite_bit = random.choice(walls)

            nx, ny = x + dx, y + dy
            if 0 <= nx < self.width and 0 <= ny < self.height:
                if ((self.grid[y][x] & wall_bit) and
                        (self.grid[ny][nx] & opposite_bit)):
                    self.grid[y][x] &= ~wall_bit
                    self.grid[ny][nx] &= ~opposite_bit
                    counter += 1

    def to_hex_string(self) -> str:

        lines = []
        for row in self.grid:
            lines.append(''.join(f'{cell:X}' for cell in row))
        return '\n'.join(lines)

    def _enter_exit_in_42(self, pattern_cells: set) -> None:
        if self.entry in pattern_cells or self.exit in pattern_cells:
            raise ValueError("enter and exit must be out of the 42 pattern")

    def _refill_42(self, pattern_cells: set) -> None:
        for x, y in pattern_cells:
            self.grid[y][x] = 15

            if y > 0:
                self.grid[y-1][x] |= 4
            if x < self.width - 1:
                self.grid[y][x+1] |= 8
            if y < self.height - 1:
                self.grid[y+1][x] |= 1
            if x > 0:
                self.grid[y][x-1] |= 2

    def add_42_pattern(self) -> set:
        if self.width < 8 or self.height < 7:
            print("Warning: Maze too small for '42' pattern")
            return set()

        start_x = (self.width - 6) // 2
        start_y = (self.height - 5) // 2

        pattern_4 = [
            (0, 0)]

        pattern_2 = [
            (4, 0)
        ]

        pattern_cells = set()
        for dx, dy in pattern_4 + pattern_2:
            x = start_x + dx
            y = start_y + dy
            if 0 <= x < self.width and 0 <= y < self.height:
                self.grid[y][x] = 15
                pattern_cells.add((x, y))

        return pattern_cells

    def save_to_file(self, filename: str, path: str) -> None:

        try:
            with open(filename, "w") as f:
                f.write(self.to_hex_string())
                f.write('\n\n')

                f.write(f"{self.entry[0]}, {self.entry[1]}\n")
                f.write(f"{self.exit[0]}, {self.exit[1]}\n")

                f.write(f"{path}\n")
        except Exception as e:
            raise IOError(f"Cannot save maze to '{filename}': {e}")

    def display(self, path: str = "", wall_color: str = "\033[37m") -> None:

        wall = "██"
        space = "  "
        reset = "\033[0m"

        path_coords = set()
        if path != "NO_PATH":
            x, y = self.entry
            path_coords.add((x, y))
            for direction in path:
                if direction == 'N':
                    y -= 1
                elif direction == 'E':
                    x += 1
                elif direction == 'S':
                    y += 1
                elif direction == 'W':
                    x -= 1
                path_coords.add((x, y))

        print(wall_color + wall * (self.width * 2 + 1) + reset)

        for y in range(self.height):

            row = wall_color + wall + reset
            for x in range(self.width):

                if (x, y) == self.entry:
                    row += "\033[32mEN\033[0m"
                elif (x, y) == self.exit:
                    row += "\033[33mEX\033[0m"
                elif (x, y) in path_coords:
                    row += "\033[31m" + wall + "\033[0m"
                else:
                    row += space

                if self.grid[y][x] & 2:
                    row += wall_color + wall + reset
                else:
                    if (x, y) in path_coords and (x + 1, y) in path_coords:
                        row += "\033[31m" + wall + "\033[0m"
                    else:
                        row += space
            print(row)

            row = wall_color + wall + reset
            for x in range(self.width):

                if self.grid[y][x] & 4:
                    row += wall_color + wall + reset
                else:
                    if (x, y) in path_coords and (x, y + 1) in path_coords:
                        row += "\033[31m" + wall + "\033[0m"
                    else:
                        row += space
                row += wall_color + wall + reset
            print(row)
