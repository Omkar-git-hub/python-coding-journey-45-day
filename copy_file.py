import os
import shutil


def copy_file(source, destination):
    """
    Copy a file from source to destination.

    Args:
        source (str): Path to the source file.
        destination (str): Path to the destination file.

    Returns:
        bool: True if the file was copied successfully, False otherwise.
    """
    if not os.path.exists(source):
        print(f"Error: Source file '{source}' does not exist.")
        return False

    try:
        shutil.copy2(source, destination)
        print(f"File '{source}' copied successfully to '{destination}'.")
        return True
    except Exception as e:
        print(f"Error copying file: {e}")
        return False


if __name__ == "__main__":
    # Example usage
    source_file = "source.txt"
    dest_file = "destination.txt"

    # Create a dummy source file for demonstration
    with open(source_file, "w") as f:
        f.write("This is a test file for copying.")

    copy_file(source_file, dest_file)

    # Cleanup
    if os.path.exists(source_file):
        os.remove(source_file)
    if os.path.exists(dest_file):
        os.remove(dest_file)