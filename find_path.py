
def find_path(grid: list[list[int]],
              start: tuple[int, int],
              end: tuple[int, int],
              width: int,
              height: int) -> str:

    hex_to_direc = {
        0: [0, 0, 0, 0],
        1: [1, 0, 0, 0],
        2: [0, 1, 0, 0],
        3: [1, 1, 0, 0],
        4: [0, 0, 1, 0],
        5: [1, 0, 1, 0],
        6: [0, 1, 1, 0],
        7: [1, 1, 1, 0],
        8: [0, 0, 0, 1],
        9: [1, 0, 0, 1],
        10: [0, 1, 0, 1],
        11: [1, 1, 0, 1],
        12: [0, 0, 1, 1],
        13: [1, 0, 1, 1],
        14: [0, 1, 1, 1],
        15: [1, 1, 1, 1],
    }

    maze = []
    for row in grid:
        maze_row = []
        for cell in row:
            maze_row.append(hex_to_direc[cell])
        maze.append(maze_row)

    sx, sy = start
    ex, ey = end

    visited = [[0]*width for _ in range(height)]
    queue = [(sx, sy, "")]
    visited[sy][sx] = 1

    while queue:
        current = queue.pop(0)
        x, y, path = current

        if (x, y) == (ex, ey):
            return path

        nx, ny = x, y-1
        if ny >= 0 and maze[y][x][0] == 0 and visited[ny][nx] == 0:
            visited[ny][nx] = 1
            queue.append((nx, ny, path + "N"))

        nx, ny = x+1, y
        if nx < width and maze[y][x][1] == 0 and visited[ny][nx] == 0:
            visited[ny][nx] = 1
            queue.append((nx, ny, path + "E"))

        nx, ny = x, y+1
        if ny < height and maze[y][x][2] == 0 and visited[ny][nx] == 0:
            visited[ny][nx] = 1
            queue.append((nx, ny, path + "S"))

        nx, ny = x-1, y
        if nx >= 0 and maze[y][x][3] == 0 and visited[ny][nx] == 0:
            visited[ny][nx] = 1
            queue.append((nx, ny, path + "W"))

    return "NO_PATH"
