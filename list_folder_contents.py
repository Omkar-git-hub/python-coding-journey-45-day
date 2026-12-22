<import os

def list_folder_contents(path: str) -> list[str]:
    """
    Return a list of entries (files and directories) in the given folder path.

    Parameters
    ----------
    path : str
        The path to the folder whose contents should be listed.

    Returns
    -------
    list[str]
        A list of entry names in the specified folder.

    Raises
    ------
    FileNotFoundError
        If the specified path does not exist.
    NotADirectoryError
        If the specified path is not a directory.
    """
    if not os.path.exists(path):
        raise FileNotFoundError(f"The path '{path}' does not exist.")
    if not os.path.isdir(path):
        raise NotADirectoryError(f"The path '{path}' is not a directory.")
    return os.listdir(path)

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="List contents of a folder.")
    parser.add_argument("folder", help="Path to the folder to list.")
    args = parser.parse_args()
    try:
        contents = list_folder_contents(args.folder)
        for entry in contents:
            print(entry)
    except Exception as e:
        print(f"Error: {e}")>