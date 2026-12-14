# todo_list.py
"""
A simple module to manage a to-do list.

This module provides basic functionality to add, remove, and display tasks.
The tasks are stored in a list in memory. The module is intentionally
minimalistic and does not persist data to disk.

Functions
---------
add_task(task: str) -> None
    Add a new task to the list.

remove_task(task: Union[str, int]) -> None
    Remove a task from the list. If ``task`` is a string, the first
    occurrence of that string is removed. If ``task`` is an integer,
    it is treated as a 1‑based index into the list.

display_tasks() -> None
    Print all current tasks with their 1‑based index.

clear_tasks() -> None
    Remove all tasks from the list.
"""

from __future__ import annotations

from typing import Union, List

# The in‑memory list that holds all tasks.
tasks: List[str] = []


def add_task(task: str) -> None:
    """
    Add a new task to the list.

    Parameters
    ----------
    task : str
        The task description to add.

    Returns
    -------
    None
    """
    if not isinstance(task, str):
        raise TypeError("Task must be a string")
    tasks.append(task)


def remove_task(task: Union[str, int]) -> None:
    """
    Remove a task from the list.

    Parameters
    ----------
    task : Union[str, int]
        If a string, the first occurrence of that string is removed.
        If an integer, it is treated as a 1‑based index into the list.

    Raises
    ------
    ValueError
        If the task is not found or the index is out of range.
    TypeError
        If the argument is neither a string nor an integer.
    """
    if isinstance(task, str):
        try:
            tasks.remove(task)
        except ValueError as exc:
            raise ValueError(f"Task '{task}' not found") from exc
    elif isinstance(task, int):
        index = task - 1  # Convert to 0‑based index
        if 0 <= index < len(tasks):
            del tasks[index]
        else:
            raise ValueError(f"Index {task} is out of range")
    else:
        raise TypeError("Task must be a string or an integer index")


def display_tasks() -> None:
    """
    Print all current tasks with their 1‑based index.

    Returns
    -------
    None
    """
    if not tasks:
        print("No tasks in the list.")
        return

    for idx, task in enumerate(tasks, start=1):
        print(f"{idx}. {task}")


def clear_tasks() -> None:
    """
    Remove all tasks from the list.

    Returns
    -------
    None
    """
    tasks.clear()