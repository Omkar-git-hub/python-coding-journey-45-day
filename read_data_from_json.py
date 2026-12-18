"""
read_data_from_json.py

Utility module to read JSON data from a file.

This module provides a single function `read_json_file` that reads a JSON
file from the given path and returns the parsed data. It handles common
errors such as file not found, permission errors, and JSON decoding
errors, raising informative exceptions in each case.

The function is intentionally lightweight and does not depend on any
external libraries beyond the Python standard library, ensuring it
remains compatible with the existing project structure and conventions.
"""

import json
from pathlib import Path
from typing import Any, Dict, List, Union


def read_json_file(file_path: Union[str, Path]) -> Union[Dict[Any, Any], List[Any]]:
    """
    Read and parse a JSON file.

    Parameters
    ----------
    file_path : str | Path
        Path to the JSON file to read.

    Returns
    -------
    dict | list
        The parsed JSON data. The return type depends on the top-level
        JSON structure: a dictionary for JSON objects, or a list for
        JSON arrays.

    Raises
    ------
    FileNotFoundError
        If the file does not exist.
    PermissionError
        If the file cannot be accessed due to insufficient permissions.
    json.JSONDecodeError
        If the file contents are not valid JSON.
    """
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"JSON file not found: {file_path}")

    if not path.is_file():
        raise ValueError(f"Path is not a file: {file_path}")

    try:
        with path.open("r", encoding="utf-8") as f:
            data = json.load(f)
    except PermissionError as e:
        raise PermissionError(f"Permission denied when reading JSON file: {file_path}") from e
    except json.JSONDecodeError as e:
        raise json.JSONDecodeError(f"Invalid JSON in file {file_path}: {e.msg}", e.doc, e.pos) from e

    return data