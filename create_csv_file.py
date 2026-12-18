import csv
from typing import List, Dict, Any, Union


def create_csv_file(
    data: Union[List[Dict[str, Any]], List[List[Any]]],
    filename: str,
) -> None:
    """
    Create a CSV file from the provided data.

    The function supports two data formats:
    1. A list of dictionaries – the dictionary keys are used as the header row.
    2. A list of lists – each inner list represents a row; no header is written.

    Args:
        data: The data to write to the CSV file.
        filename: The path (including the file name) where the CSV will be saved.

    Raises:
        ValueError: If ``data`` is empty.
        TypeError: If the data format is not supported.
    """
    if not data:
        raise ValueError("Data must contain at least one row.")

    # Open the file for writing with UTF-8 encoding and proper newline handling.
    with open(filename, mode="w", newline="", encoding="utf-8") as csvfile:
        # Determine the data structure based on the first element.
        first_elem = data[0]

        if isinstance(first_elem, dict):
            # Ensure all rows are dictionaries with the same keys.
            fieldnames = list(first_elem.keys())
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            for row in data:
                if not isinstance(row, dict):
                    raise TypeError("All rows must be dictionaries when using dict format.")
                writer.writerow(row)
        elif isinstance(first_elem, (list, tuple)):
            writer = csv.writer(csvfile)
            for row in data:
                if not isinstance(row, (list, tuple)):
                    raise TypeError("All rows must be list or tuple when using list format.")
                writer.writerow(row)
        else:
            raise TypeError(
                "Data must be a list of dictionaries or a list of lists/tuples."
            )


if __name__ == "__main__":
    # Example usage
    sample_data = [
        {"Name": "Alice", "Age": 30, "City": "New York"},
        {"Name": "Bob", "Age": 25, "City": "Los Angeles"},
        {"Name": "Charlie", "Age": 35, "City": "Chicago"},
    ]

    csv_path = "sample.csv"
    create_csv_file(sample_data, csv_path)
    print(f"CSV file created at: {csv_path}")