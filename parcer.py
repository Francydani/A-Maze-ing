from typing import Any


def parse_values(data: dict[str, str]) -> dict[str, Any]:
    """
    Validates and converts the data types from the configuration file.

    Arguments:
        data (dict of str keys and str values): Dictionary with keys and
            values in str.

    Returns:
        dict of str keys and values: Dictionary with the received data
            validated and converted as needed.

    Raises:
        ValueError: If a value is out of range or written improperly.
    """
    new_data: dict[str, Any] = {}
    width = int(data["WIDTH"])
    if width < 2 or width > 50:
        raise ValueError("WIDTH must be between 2 and 50")
    new_data["WIDTH"] = width
    height = int(data["HEIGHT"])
    if height < 2 or height > 20:
        raise ValueError("HEIGHT must be between 2 and 20")
    new_data["HEIGHT"] = height
    for key in ("ENTRY", "EXIT"):
        coor = data[key].split(",")
        if len(coor) != 2:
            raise ValueError(f"{key} must have format x,y")
        x = int(coor[0].strip())
        y = int(coor[1].strip())

        width = new_data["WIDTH"]
        height = new_data["HEIGHT"]
        if x < 0 or x >= width:
            raise ValueError(f"{key} coordinates ({x}, {y}) are out of bounds")
        if y < 0 or y >= height:
            raise ValueError(f"{key} coordinates ({x}, {y}) are out of bounds")
        new_data[key] = (x, y)
    if new_data["ENTRY"] == new_data["EXIT"]:
        raise ValueError("ENTRY and EXIT cannot be the same cell")
    if data["PERFECT"] == "True":
        new_data["PERFECT"] = True
    elif data["PERFECT"] == "False":
        new_data["PERFECT"] = False
    else:
        raise ValueError("PERFECT must be 'True' or 'False'")
    if not data["OUTPUT_FILE"]:
        raise ValueError("OUTPUT_FILE cannot be empty")
    new_data["OUTPUT_FILE"] = data["OUTPUT_FILE"]

    if "SEED" in data:
        new_data["SEED"] = int(data["SEED"])

    return new_data


def validate_keys(data: dict[str, str]) -> None:
    """
    Verifies that mandatory keys exist and that no keys are invalid.

    Arguments:
        data (dict of str keys and values): Dictionary with the parsed
            keys extracted from the configuration file.

    Raises:
        ValueError: If any mandatory key is missing or any keys are invalid.
    """
    keys = {"WIDTH", "HEIGHT", "ENTRY", "EXIT", "OUTPUT_FILE", "PERFECT"}
    optional_key = {"SEED"}
    allowed_keys = keys | optional_key
    received_key = set(data.keys())
    missing = keys - received_key
    if missing:
        raise ValueError(
            f"Required key missing: {missing}\n"
            "Go to your file: <config.txt>")
    unknown = received_key - allowed_keys
    if unknown:
        raise ValueError(f"Invalid Keys: {unknown}")


def load_config(program: str) -> dict[str, Any]:
    """
    Reads, validates, and loads parameters from a configuration file.

    Arguments:
        program: Path or name of the configuration file.

    Returns:
        dict of str keys and Any values: Dictionary with all parameters
            validated and properly typed.

    Raises:
        ValueError: If syntax errors, duplicated keys, or invalid keys.
    """
    data: dict[str, str] = {}
    with open(program, "r") as file:
        for line in file:
            line = line.strip()
            if len(line) > 0:
                if line[0] == "#":
                    continue
            else:
                continue
            if "=" in line:
                key, value = line.split("=", 1)
                clean_key = key.strip()
                if clean_key in data:
                    raise ValueError(f"Duplicate key: '{clean_key}'")
                data[key.strip()] = value.strip()
            else:
                raise ValueError(
                    "Syntax error, correct your file <config.txt>")
        validate_keys(data)
        config = parse_values(data)
    return config
