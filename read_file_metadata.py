import os
import sys
from datetime import datetime


def get_file_metadata(file_path):
    """
    Reads and returns metadata for a given file.

    Args:
        file_path (str): The path to the file.

    Returns:
        dict: A dictionary containing file metadata, or None if the file does not exist.
    """
    if not os.path.exists(file_path):
        return None

    try:
        stat_info = os.stat(file_path)

        metadata = {
            "name": os.path.basename(file_path),
            "path": os.path.abspath(file_path),
            "size_bytes": stat_info.st_size,
            "size_readable": format_file_size(stat_info.st_size),
            "created": datetime.fromtimestamp(stat_info.st_ctime).strftime("%Y-%m-%d %H:%M:%S"),
            "modified": datetime.fromtimestamp(stat_info.st_mtime).strftime("%Y-%m-%d %H:%M:%S"),
            "accessed": datetime.fromtimestamp(stat_info.st_atime).strftime("%Y-%m-%d %H:%M:%S"),
            "is_file": os.path.isfile(file_path),
            "is_dir": os.path.isdir(file_path),
            "extension": os.path.splitext(file_path)[1]
        }

        return metadata

    except Exception as e:
        print(f"Error reading metadata for {file_path}: {e}")
        return None


def format_file_size(size_bytes):
    """
    Converts file size in bytes to a human-readable string.

    Args:
        size_bytes (int): Size in bytes.

    Returns:
        str: Human-readable size string.
    """
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.2f} PB"


def display_metadata(metadata):
    """
    Displays file metadata in a formatted way.

    Args:
        metadata (dict): Dictionary containing file metadata.
    """
    if not metadata:
        print("No metadata available.")
        return

    print("-" * 30)
    print(f"File Name:    {metadata['name']}")
    print(f"Path:         {metadata['path']}")
    print(f"Size:         {metadata['size_readable']} ({metadata['size_bytes']} bytes)")
    print(f"Extension:    {metadata['extension'] or 'N/A'}")
    print(f"Created:      {metadata['created']}")
    print(f"Modified:     {metadata['modified']}")
    print(f"Accessed:     {metadata['accessed']}")
    print("-" * 30)


def main():
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
    else:
        file_path = input("Enter the file path: ").strip()

    metadata = get_file_metadata(file_path)

    if metadata is None:
        print(f"File '{file_path}' does not exist or cannot be accessed.")
    else:
        display_metadata(metadata)


if __name__ == "__main__":
    main()