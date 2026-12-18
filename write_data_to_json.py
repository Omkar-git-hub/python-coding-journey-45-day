import json
from typing import Any, Dict


def write_data_to_json(data: Any, filename: str = "data.json") -> None:
    """
    Write the given data to a JSON file.

    Args:
        data: The data to be serialized to JSON. Must be JSON serializable.
        filename: The name of the file to write to. Defaults to "data.json".
    """
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


def update_json_file(filename: str, updates: Dict[str, Any]) -> Dict[str, Any]:
    """
    Update an existing JSON file with the provided key‑value pairs.

    The function reads the JSON content from ``filename`` (creating an empty
    dictionary if the file does not exist), merges the ``updates`` dictionary
    into it, and writes the result back to the same file.

    Args:
        filename: Path to the JSON file to be updated.
        updates: A dictionary containing the keys and values to update or add.

    Returns:
        The updated dictionary that was written to the file.

    Raises:
        ValueError: If the existing JSON content is not a dictionary.
    """
    # Load existing data or start with an empty dict
    try:
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        data = {}
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON in {filename}: {e}")

    if not isinstance(data, dict):
        raise ValueError("JSON root must be a dictionary to perform updates.")

    # Merge updates
    data.update(updates)

    # Write back to file
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

    return data