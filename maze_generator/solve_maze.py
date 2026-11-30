def solve_maze(
        grid: list[list[int]],
        entry: tuple[int, int],
        exit_pos: tuple[int, int]
) -> str:
    """
    Maze solution Breadth-First Search algorithm to find the shortest
    path between ENTRY and EXIT.

    Arguments:
        grid (list of lists of ints): 2D list representing the maze cells
            and their walls.
        entry (tuple of ints): Starting coordinates (x, y) of maze path.
        exit_post (tuple of ints): Finishing coordinates (x, y) of maze path.

    Returns:
        str: A string of characters with the path cardinal directions.
    """
    queue: list[tuple[int, int]] = [entry]
    visited: set[tuple[int, int]] = {entry}
    came_from: dict[tuple[int, int], tuple[tuple[int, int], str]] = {}

    while queue:
        current = queue.pop(0)
        if current == exit_pos:
            break
        x, y = current
        cell = grid[y][x]
        # check north
        if not (cell & 1):
            neighbor = (x, y - 1)
            if neighbor not in visited:
                came_from[neighbor] = (current, "N")
                visited.add(neighbor)
                queue.append(neighbor)

        # check east
        if not (cell & 2):
            neighbor = (x + 1, y)
            if neighbor not in visited:
                came_from[neighbor] = (current, "E")
                visited.add(neighbor)
                queue.append(neighbor)

        # check south
        if not (cell & 4):
            neighbor = (x, y + 1)
            if neighbor not in visited:
                came_from[neighbor] = (current, "S")
                visited.add(neighbor)
                queue.append(neighbor)

        # check west
        if not (cell & 8):
            neighbor = (x - 1, y)
            if neighbor not in visited:
                came_from[neighbor] = (current, "W")
                visited.add(neighbor)
                queue.append(neighbor)

    if exit_pos not in came_from and exit_pos != entry:
        raise ValueError("The entry or exit has landed on block 42,\n"
                         "  Try another <ENTRY> or <EXIT>")

    curr = exit_pos
    steps: list[str] = []
    while curr != entry:
        prev_cell, letter = came_from[curr]
        steps.append(letter)
        curr = prev_cell
    steps.reverse()
    path = "".join(steps)
    return path
