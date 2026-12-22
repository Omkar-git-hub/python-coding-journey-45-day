import os


def find_file_size(file_path):
    """
    Return the size of the file located at *file_path* in bytes.

    Raises:
        FileNotFoundError: If the specified file does not exist.
    """
    if not os.path.isfile(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    return os.path.getsize(file_path)


if __name__ == "__main__":
    path = input("Enter the file path: ")
    try:
        size = find_file_size(path)
        print(f"Size of '{path}' is {size} bytes.")
    except FileNotFoundError as e:
        print(e)