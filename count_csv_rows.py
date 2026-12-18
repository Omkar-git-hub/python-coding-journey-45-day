import csv


def count_csv_rows(file_path):
    """
    Count the number of rows in a CSV file.

    Args:
        file_path (str): Path to the CSV file.

    Returns:
        int: Number of rows in the CSV file.
    """
    try:
        with open(file_path, 'r', newline='') as csvfile:
            reader = csv.reader(csvfile)
            row_count = sum(1 for _ in reader)
        return row_count
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        return 0
    except Exception as e:
        print(f"Error reading file: {e}")
        return 0


if __name__ == "__main__":
    file_path = "data.csv"
    rows = count_csv_rows(file_path)
    if rows > 0:
        print(f"Number of rows in {file_path}: {rows}")