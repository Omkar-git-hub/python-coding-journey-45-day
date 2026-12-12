<code>
"""
A simple in-memory To-Do List implementation.

This module provides a minimal API for managing a list of tasks.
It is intentionally lightweight and does not persist data to disk.
The API is designed to be used programmatically or via a simple
interactive shell.

Functions
---------
add_task(task: str) -> None
    Add a new task to the list.

get_tasks() -> list[str]
    Return a copy of the current list of tasks.

remove_task(index: int) -> None
    Remove the task at the given index (0‑based). Raises IndexError
    if the index is out of range.

clear_tasks() -> None
    Remove all tasks from the list.

Example
-------
>>> add_task("Buy milk")
>>> add_task("Write report")
>>> get_tasks()
['Buy milk', 'Write report']
>>> remove_task(0)
>>> get_tasks()
['Write report']
"""

from __future__ import annotations

__all__ = [
    "add_task",
    "get_tasks",
    "remove_task",
    "clear_tasks",
]

# Internal storage for tasks
_tasks: list[str] = []


def add_task(task: str) -> None:
    """
    Add a new task to the to‑do list.

    Parameters
    ----------
    task : str
        The task description to add.

    Raises
    ------
    TypeError
        If *task* is not a string.
    """
    if not isinstance(task, str):
        raise TypeError("Task must be a string")
    _tasks.append(task)


def get_tasks() -> list[str]:
    """
    Return a copy of the current list of tasks.

    Returns
    -------
    list[str]
        A shallow copy of the internal task list.
    """
    return list(_tasks)


def remove_task(index: int) -> None:
    """
    Remove the task at the specified index.

    Parameters
    ----------
    index : int
        Zero‑based index of the task to remove.

    Raises
    ------
    IndexError
        If the index is out of bounds.
    TypeError
        If *index* is not an integer.
    """
    if not isinstance(index, int):
        raise TypeError("Index must be an integer")
    try:
        del _tasks[index]
    except IndexError as exc:
        raise IndexError(f"Index {index} out of range") from exc


def clear_tasks() -> None:
    """
    Remove all tasks from the list.
    """
    _tasks.clear()
</code>