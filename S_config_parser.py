import sys
from typing import Any
from S_config_validator import MazeConfig
from pydantic import ValidationError


def string_to_dict(content: str) -> dict[str, str]:
    """Convert configuration text into a dictionary.

    The content is received as a single string from file.read().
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


def convert_values(pairs: dict[str, str]) -> dict[str, Any]:
    """convert coordinate strings into tuples."""
    converted_pairs: dict[str, Any] = {}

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
    """Assemble all the above functions"""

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
