<code>
#!/usr/bin/env python3
"""
read_data_from_csv.py

This module provides a simple utility to read data from a CSV file.
The data is returned as a list of rows, where each row is a list of strings.
"""

import csv
from typing import List


def read_data_from_csv(file_path: str) -> List[List[str]]:
    """
    Read data from a CSV file and return it as a list of rows.

    Each row is represented as a list of strings. The function uses the
    standard library `csv` module to handle CSV parsing, which correctly
    handles quoted fields, delimiters, and line terminators.

    Parameters
    ----------
    file_path : str
        Path to the CSV file to read.

    Returns
    -------
    List[List[str]]
        A list containing all rows from the CSV file. If the file is empty,
        an empty list is returned.

    Raises
    ------
    FileNotFoundError
        If the specified file does not exist.
    """
    data: List[List[str]] = []

    try:
        with open(file_path, mode="r", newline="", encoding="utf-8") as csvfile:
            reader = csv.reader(csvfile)
            for row in reader:
                data.append(row)
    except FileNotFoundError as exc:
        raise FileNotFoundError(f"File not found: {file_path}") from exc

    return data


if __name__ == "__main__":
    # Demo usage: read a CSV file named 'sample.csv' in the current directory.
    import os

    demo_file = "sample.csv"
    if os.path.exists(demo_file):
        try:
            rows = read_data_from_csv(demo_file)
            print(f"Read {len(rows)} rows from '{demo_file}':")
            for i, row in enumerate(rows, start=1):
                print(f"Row {i}: {row}")
        except Exception as e:
            print(f"Error reading CSV: {e}")
    else:
        print(f"Demo file '{demo_file}' does not exist. Create it to test the function.")
</code>