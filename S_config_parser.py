import sys
from S_config_validator import MazeConfig
from pydantic import ValidationError


def string_to_dict(content: str) -> dict[str, str]:
    """Parse configuration text into a dictionary.

    Ignore blank lines and comments, then extract key-value pairs
    separated by the first '=' character.

    Args:
        content: Configuration file content as a string.

    Returns:
        A dictionary containing the configuration keys and values.

    Raises:
        ValueError: If a line has invalid syntax, an empty key or
            value, or a duplicate key.
    """
    pairs = {}

    for line in content.splitlines():
        if line.strip() == "":
            continue

        if line.strip().startswith("#"):
            continue

        if "=" not in line:
            raise ValueError(f"Invalid configuration line: {line}")

        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip()

        if not key or not value:
            raise ValueError(f"Empty key or value: {line}")

        if key in pairs:
            raise ValueError(f"Duplicate key: {key}")

        pairs[key] = value

    return pairs


def convert_values(pairs: dict) -> dict:
    converted_pairs: dict[str, str | tuple[str, ...] | int | None] = {}
    """Convert configuration values into their required data types.

    Split ENTRY and EXIT values into coordinate tuples.
    Convert SEED into an integer or None.
    Leave other configuration values unchanged.

    Args:
        pairs: Dictionary containing configuration keys and values.

    Returns:
        A dictionary with ENTRY and EXIT represented as tuples,
        SEED as an integer or None, and other values as strings.

    Raises:
        ValueError: If ENTRY or EXIT does not contain exactly
            two coordinates, or if SEED cannot be converted to an integer.
    """
    converted_pairs = {}

    for key, value in pairs.items():

        if key in ("ENTRY", "EXIT"):
            coordinates = value.split(",")

            if len(coordinates) != 2:
                raise ValueError(f"{key} must contain exactly 2 coordinates.")

            converted_pairs[key] = tuple(coordinates)

        elif key == "SEED":
            if value == "None":
                converted_pairs[key] = None
            else:
                converted_pairs[key] = int(value)

        else:
            converted_pairs[key] = value

    return converted_pairs


def parse_config(filename: str) -> MazeConfig:
    """Read, parse, and validate a maze configuration file.

    Read the specified file, convert its contents into a dictionary,
    process coordinate values, and validate the configuration
    using the MazeConfig Pydantic model.

    Args:
        filename: Path to the configuration file.

    Returns:
        A validated MazeConfig instance.

    Raises:
        SystemExit: If the configuration file cannot be found.
        ValidationError: If configuration values fail Pydantic validation.
        ValueError: If the configuration file contains invalid syntax.
    """

    try:
        with open(filename, "r") as file:
            content = file.read()

    except FileNotFoundError:
        print("Error: Configuration file not found.")
        sys.exit(1)

    pairs = string_to_dict(content)
    config = convert_values(pairs)

    return MazeConfig(**config)


if __name__ == "__main__":

    if len(sys.argv) != 2:
        print("Usage: python3 a_maze_ing.py <config_file>")
        sys.exit(1)

    try:
        parsed = parse_config(sys.argv[1])

    except ValidationError as e:
        print(f"Pydantic, invalid config error: {e}")
        sys.exit(1)

    except ValueError as e:
        print(f"Parser error: {e}")
        sys.exit(1)
