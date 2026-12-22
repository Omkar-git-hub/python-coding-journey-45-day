#!/usr/bin/env python3
"""
Utility to create multiple directories.

This module provides a helper function `create_multiple_folders` that accepts an iterable of folder names
and creates each directory if it does not already exist. The function returns a list of the paths
that were created. The module also supports a simple command‑line interface for quick use.

Example
-------
>>> from create_multiple_folders import create_multiple_folders
>>> created = create_multiple_folders(['dir1', 'dir2/subdir'])
>>> print(created)
['dir1', 'dir2/subdir']
"""

import os
from pathlib import Path
from typing import Iterable, List


def create_multiple_folders(folder_names: Iterable[str]) -> List[str]:
    """
    Create multiple directories.

    Parameters
    ----------
    folder_names : Iterable[str]
        An iterable of folder names or paths to create.

    Returns
    -------
    List[str]
        A list containing the absolute paths of the directories that were created.
        Existing directories are ignored and not included in the returned list.
    """
    created_paths: List[str] = []

    for name in folder_names:
        path = Path(name).expanduser().resolve()
        if not path.exists():
            path.mkdir(parents=True, exist_ok=True)
            created_paths.append(str(path))

    return created_paths


if __name__ == "__main__":
    import argparse
    import sys

    parser = argparse.ArgumentParser(
        description="Create multiple directories from the command line."
    )
    parser.add_argument(
        "folders",
        nargs="+",
        help="Names or paths of directories to create.",
    )
    args = parser.parse_args()

    created = create_multiple_folders(args.folders)
    if created:
        print("Created directories:")
        for p in created:
            print(f"  {p}")
    else:
        print("No new directories were created.", file=sys.stderr)
        sys.exit(1)