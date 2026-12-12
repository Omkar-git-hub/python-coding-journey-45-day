from __future__ import annotations

import os
from typing import List

# Import existing utility functions for file operations
try:
    from append_data_to_file import append_data_to_file
except ImportError:
    # Fallback implementation if the module is not found
    def append_data_to_file(file_path: str, data: str) -> bool:
        """Append data to a file, creating the file if it does not exist."""
        try:
            with open(file_path, "a", encoding="utf-8") as f:
                f.write(data)
            return True
        except Exception:
            return False

try:
    from read_data_from_file import read_data_from_file
except ImportError:
    # Fallback implementation if the module is not found
    def read_data_from_file(file_path: str) -> str:
        """Read the entire contents of a file and return as a string."""
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()


def add_task(task: str, file_path: str = "todo.txt") -> bool:
    """
    Append a new task to the todo list file.

    Args:
        task: The task description to add.
        file_path: Path to the todo file. Defaults to "todo.txt".

    Returns:
        True if the task was successfully written, False otherwise.

    Raises:
        TypeError: If ``task`` is not a string.
    """
    if not isinstance(task, str):
        raise TypeError("Task must be a string")

    # Ensure the task ends with a newline for proper separation
    data = task.rstrip("\n") + "\n"
    return append_data_to_file(file_path, data)


def get_tasks(file_path: str = "todo.txt") -> List[str]:
    """
    Retrieve all tasks from the todo list file.

    Args:
        file_path: Path to the todo file. Defaults to "todo.txt".

    Returns:
        A list of task strings. If the file does not exist, an empty list is returned.
    """
    if not os.path.exists(file_path):
        return []

    content = read_data_from_file(file_path)
    # Split into lines and strip any surrounding whitespace
    tasks = [line.strip() for line in content.splitlines() if line.strip()]
    return tasks


def remove_task(task: str, file_path: str = "todo.txt") -> bool:
    """
    Remove a specific task from the todo list file.

    Args:
        task: The exact task description to remove.
        file_path: Path to the todo file. Defaults to "todo.txt".

    Returns:
        True if the task was found and removed, False otherwise.
    """
    if not os.path.exists(file_path):
        return False

    tasks = get_tasks(file_path)
    try:
        tasks.remove(task)
    except ValueError:
        return False

    # Rewrite the file with the remaining tasks
    try:
        with open(file_path, "w", encoding="utf-8") as f:
            for t in tasks:
                f.write(t + "\n")
        return True
    except Exception:
        return False

# Example usage (can be removed or commented out in production)
if __name__ == "__main__":
    # Add a sample task
    add_task("Review pull request")
    # List current tasks
    print("Current tasks:", get_tasks())
    # Remove a task
    remove_task("Review pull request")
    print("Tasks after removal:", get_tasks())