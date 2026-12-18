import csv
import os
from typing import List, Any


def add_csv_row(file_path: str, row: List[Any]) -> None:
    """
    Append a single row to a CSV file.

    If the file does not exist, it will be created.
    The function does not write a header; it simply appends the provided row.

    Parameters
    ----------
    file_path : str
        Path to the CSV file.
    row : List[Any]
        A list representing the row to be added. Elements will be written as
        they are, relying on the csv module's default handling.

    Returns
    -------
    None
    """
    # Ensure the directory exists
    directory = os.path.dirname(file_path)
    if directory and not os.path.isdir(directory):
        os.makedirs(directory, exist_ok=True)

    # Open the file in append mode and write the row
    with open(file_path, mode="a", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(row)