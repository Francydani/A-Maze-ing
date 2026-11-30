"""
Main point of entry of the program and interactive menu of A-Maze-ing.

Manages the parsing of input from the command line, the initial generation of
the maze, and the interactive loop to regenerate the maze, show the solution
path, and rotate the colour themes via the terminal.
"""

import sys
import time
from typing import Any
from parcer import load_config
from maze_generator.maze_generator import MazeGenerator
from render import render_ascii
from maze_generator.save_maze import save_maze
from themes import THEMES, THEMES_42
from maze_generator.solve_maze import solve_maze


def animate_path(
        data: dict[str, Any],
        grid: list[list[int]],
        path: str,
        theme: dict[str, str],
        theme_42: dict[str, str]
) -> None:
    """
    Draws the animated solution path step by step.

    Arguments:
        data (dict of str keys and Any values): Dictionary with the validated
            configuration parametres.
        grid (list of lists of ints): 2D list that represents the initial grid
            for the creation of the maze. The ints represent the wall values of
            each cell.
        path (str): Representation in cardinal directions ('N', 'E', 'S', 'W')
            of the solution path.
        theme (dict of str keys and values): Dictionary with the colour themes
            of the maze.
        theme_42 (dict of str keys and values): Dictionary with the colour
            themes of the 42 pattern.
    """
    print("\033c\033[?25l", end="", flush=True)
    try:
        for i in range(1, len(path) + 1):
            print("\033[H", end="", flush=True)
            render_ascii(
                grid,
                data["ENTRY"],
                data["EXIT"],
                theme,
                theme_42,
                path[:i],
                show_path=True
            )
            time.sleep(0.03)
    finally:
        print("\033[?25h", end="", flush=True)


def create_and_save(
        data: dict[str, Any],
        theme: dict[str, str],
        theme_42: dict[str, str] | None = None,
) -> MazeGenerator:
    """
    Generates new maze, solves it, draws it, and saves it.

    Instance of the generator based on the configuration received, calculates
    the shortest path through Breadth-First Search, renders the maze on screen,
    and exports the result in hexadecimal format to the output file.

    Arguments:
        data (dict of str keys and Any values): Dictionary with the validated
            configuration parametres.
        theme (dict of str keys and values): Dictionary with the colour themes
            of the maze.
        theme_42 (dict of str keys and values): Dictionary with the colour
            themes of the 42 pattern. *PREGUNTAR A DANIELA*

    Returns:
        Instance of MazeGenerator with the maze created, solved, and saved.
    """
    generator = MazeGenerator(data)
    generator.maze_maker()
    show_path = False
    if generator.grid is not None:
        path = solve_maze(generator.grid, data["ENTRY"], data["EXIT"])
        render_ascii(
            generator.grid,
            data["ENTRY"],
            data["EXIT"],
            theme,
            theme_42 or theme,
            path, show_path)
        save_maze(
            data["OUTPUT_FILE"],
            generator.grid,
            data["ENTRY"],
            data["EXIT"],
            path,
        )
    return generator


def print_menu(theme: dict[str, str]) -> str:
    """
    Displays the interactive menu applying the colours of the active theme
    and captures the user's selection.

    Arguments:
        theme (dict of str keys and values): Dictionary with the active theme.

    Returns:
        str: text with the user's selected option.
    """
    reset = theme["reset"]
    title = theme["title"]
    menu = theme["menu"]
    prompt = theme["prompt"]

    print(f"\n{title}=== A-Maze-ing ==={reset}")
    print(f"{menu}1. Re-generate a new maze")
    print("2. Show / Hide the shortest path")
    print("3. Animate the shortest path")
    print("4. Rotate the wall colours")
    print("5. Color of 42 pattern")
    print(f"6. Quit{reset}")
    return input(f"{prompt}Choice? (1-6): {reset}").strip()


def main() -> None:
    """
    Executes the main flow and the interactive loop on the terminal.

    Validates the input arguments, loads the configuration file, initialises
    the maze, and manages the user's options until prpgram finalisation (Quit).

    Raises:
        OSError: If it encounters operating system errors.
        ValueError: If invalid input.
        KeyboardInterrupt: If Ctrl+C interruption.
    """
    if len(sys.argv) != 2:
        print("Usage: python3 a_maze_ing.py <config.txt>")
        return
    print("\033c", end="", flush=True)

    try:
        data = load_config(sys.argv[1])
        theme_idx = 0
        theme_42_idx = 0
        custom_42: dict[str, str] | None = None
        show_path = False
        generator = create_and_save(data, THEMES[theme_idx])
        if generator.grid is None:
            return

        while True:
            choice = print_menu(THEMES[theme_idx])
            active_42 = custom_42 or THEMES[theme_idx]
            if choice == "1":
                print("\033c", end="", flush=True)
                data["SEED"] = None
                generator = create_and_save(data, THEMES[theme_idx], active_42)
            elif choice == "2":
                print("\033c", end="", flush=True)
                show_path = not show_path
                path = solve_maze(generator.grid, data["ENTRY"], data["EXIT"])
                print("\033[u\033[J", end="")
                render_ascii(
                    generator.grid,
                    data["ENTRY"],
                    data["EXIT"],
                    THEMES[theme_idx],
                    active_42,
                    path, show_path
                )
            elif choice == "3":
                print("\033c", end="", flush=True)
                path = solve_maze(generator.grid, data["ENTRY"], data["EXIT"])
                animate_path(
                    data,
                    generator.grid,
                    path,
                    THEMES[theme_idx],
                    active_42
                )
                show_path = True
            elif choice == "4":
                print("\033c", end="", flush=True)
                theme_idx = (theme_idx + 1) % len(THEMES)
                custom_42 = None
                path = solve_maze(generator.grid, data["ENTRY"], data["EXIT"])
                show_path = True
                render_ascii(
                    generator.grid,
                    data["ENTRY"],
                    data["EXIT"],
                    THEMES[theme_idx],
                    THEMES[theme_idx],
                    path, show_path
                )
            elif choice == "5":
                print("\033c", end="", flush=True)
                custom_42 = THEMES_42[theme_42_idx]
                theme_42_idx = (theme_42_idx + 1) % len(THEMES_42)
                path = solve_maze(generator.grid, data["ENTRY"], data["EXIT"])
                render_ascii(
                    generator.grid, data["ENTRY"], data["EXIT"],
                    THEMES[theme_idx], custom_42, path, show_path
                )
            elif choice == "6":
                break
            else:
                print(
                    f"{'\033[1;38;5;165m'}Invalid option."
                    f" Please enter a number from 1 to 6.{'\033[0m'}"
                )

    except (OSError, ValueError) as e:
        print(f"{'\033[1;38;5;160m'}Error: {e}{'\033[0m'}")
    except KeyboardInterrupt:
        print(f"\n\n{'\033[1;38;5;160m'}KeyboardInterrupt{'\033[0m'}")


if __name__ == "__main__":
    main()
