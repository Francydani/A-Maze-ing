def get_path_coords(
        entry: tuple[int, int], path: str
) -> set[tuple[int, int]]:
    """
    Converts a path of cardinal directions ('N'. 'E', 'S', 'W') into
    coordinates.

    Arguments:
        entry (tuple of ints): Coordinates (x, y) of the starting point
            of the solution path.
        path (str): Representation in cardinal directions ('N', 'E', 'S', 'W')
            of the solution path.

    Returns:
        set of tuples of ints: Coordinates (x, y) of the complete path.
    """
    x, y = entry
    coords: set[tuple[int, int]] = set()
    for step in path.upper():
        if step == "N":
            y -= 1
        elif step == "S":
            y += 1
        elif step == "E":
            x += 1
        elif step == "W":
            x -= 1
        coords.add((x, y))
    return coords


def render_ascii(
        grid: list[list[int]],
        entry: tuple[int, int],
        exit_post: tuple[int, int],
        theme: dict[str, str],
        theme_42: dict[str, str],
        path: str,
        show_path: bool) -> None:
    """
    Paints the maze on terminal using ASCII character rendering.

    Runs through the bit mask grid row by row, drawing the external and
    internal walls, the entry and exit points, and the 42 pattern block.

    Arguments:
        grid (list of lists of ints): 2D list that represents the initial
            grid for the creation of the maze. The ints represent the wall
            values of each cell.
        entry (tuple of two ints): Coordinates (x, y) of the starting point
            of the solution path.
        exit_post (tuple of two ints): Coordinates (x, y) of the exit point of
            the solution path.
        theme (dict of str keys and values): Dictionary with the colour themes
            of the maze.
        theme_42 (dict of str keys and values): Dictionary with the colour
            themes of the 42 pattern.
        path (str): Representation in cardinal directions ('N', 'E', 'S', 'W')
            of the solution path.
        show_path (bool): Flag that indicates whether the solution is drawn or
            not
    """
    color = theme["wall"]
    entry_sq = theme["entry"]
    exit_sq = theme["exit"]
    reset = theme["reset"]
    block_color = theme_42["block_42"]
    fund_color = theme["fund"]
    path_theme = theme["path"]
    fund_42 = theme_42["fund_42"]

    # path coordinates (if the path is flagged to be displayed)
    path_coords = get_path_coords(entry, path) if show_path else set()
    # complete route joining coordinates, entry, and exit
    route_nodes = path_coords | {entry, exit_post} if show_path else set()

    for y, row in enumerate(grid):
        top_line = ""
        mid_line = ""
        for x, cell in enumerate(row):
            # 42 pattern block detection
            is_42 = (cell == 15)
            top_42 = (y > 0 and grid[y - 1][x] == 15)
            left_42 = (x > 0 and grid[y][x - 1] == 15)
            diag_42 = (x > 0 and y > 0 and grid[y - 1][x - 1] == 15)
            c_corner = (
                block_color
                if (is_42 or top_42 or left_42 or diag_42)
                else color)
            c_north = block_color if (is_42 or top_42) else color
            c_west = block_color if (is_42 or left_42) else color

            # building north (upper border)
            top_line += c_corner + "  " + reset
            if cell & 1:
                top_line += c_north + "  " + reset
            # checking whether it's in the path and can be painted
            elif show_path and (
                x, y) in route_nodes and (
                    x, y - 1) in route_nodes:
                top_line += path_theme + "  " + reset
            else:
                top_line += fund_color + "  " + reset
            # building left side and cell interior
            if cell & 8:
                mid_line += c_west + "  " + reset
            # checking whether it's in the path and can be painted
            elif show_path and (
                x, y) in route_nodes and (
                    x - 1, y) in route_nodes:
                mid_line += path_theme + "  " + reset
            else:
                mid_line += fund_color + "  " + reset

            # painting cell interior following priority
            if is_42:
                mid_line += fund_42 + "  " + reset
            elif (x, y) == entry:
                mid_line += entry_sq + "  " + reset
            elif (x, y) == exit_post:
                mid_line += exit_sq + "  " + reset
            elif (x, y) in path_coords:
                mid_line += path_theme + "  " + reset
            else:
                mid_line += fund_color + "  " + reset
        # painting right side
        top_line += color + "  " + reset
        if row[-1] & 2:
            mid_line += color + "  " + reset
        else:
            mid_line += fund_color + "  " + reset
        print(top_line)
        print(mid_line)

    # painting bottom border and right corner
    bottom_line = ""
    for cell in grid[-1]:
        bottom_line += color + "  " + reset
        if cell & 4:
            bottom_line += color + "  " + reset
        else:
            bottom_line += fund_color + "  " + reset
    bottom_line += color + "  " + reset
    print(bottom_line)
