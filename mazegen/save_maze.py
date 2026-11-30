def save_maze(
        program: str, grid: list[list[int]],
        entry: tuple[int, int], exit_post: tuple[int, int],
        path: str) -> None:
    """
    Saves the realized maze, its entry and exit coordinates, and the
    solution path.

    Arguments:
        program (.txt): Output file path where the maze will be saved.
        grid (list of lists of ints): 2D list representing the maze cells
            and their walls.
        entry (tuple of ints): Starting coordinates (x, y) of maze path.
        exit_post (tuple of ints): Finishing coordinates (x, y) of maze path.
        path (str): Sequence of characters with the cardinal directions of the
            solution.
    """
    with open(program, "w") as file:
        for grow in grid:
            tex = ""
            for value in grow:
                tex += f"{value:X}"
            file.write(f"{tex}\n")
        file.write("\n")
        e_x, e_y = entry
        p_x, p_y = exit_post
        file.write(f"{e_x},{e_y}\n")
        file.write(f"{p_x},{p_y}\n")
        pat = path.upper()
        pat = pat.strip()
        file.write(f"{pat}\n")
