"""
A simple todo list manager.

The todo list is stored as a list of dictionaries, each representing a task with
the following keys:
- "id": a unique integer identifier for the task
- "name": the name/description of the task
- "completed": a boolean indicating whether the task is completed

Functions provided:
- add_task(task_list, name): adds a new task with the given name.
- remove_task(task_list, task_id): removes the task with the given id.
- update_task_name(task_list, task_id, new_name): updates the name of the task.
- mark_task_completed(task_list, task_id): marks the task as completed.
- get_task(task_list, task_id): returns the task dictionary for the given id.
- list_tasks(task_list): returns a copy of the task list.
"""

from typing import List, Dict, Any


def _generate_next_id(task_list: List[Dict[str, Any]]) -> int:
    """Generate the next unique task id based on the current list."""
    if not task_list:
        return 1
    return max(task["id"] for task in task_list) + 1


def add_task(task_list: List[Dict[str, Any]], name: str) -> Dict[str, Any]:
    """
    Add a new task to the list.

    Parameters:
        task_list: The list that holds all tasks.
        name: The name/description of the new task.

    Returns:
        The newly created task dictionary.
    """
    new_task = {"id": _generate_next_id(task_list), "name": name, "completed": False}
    task_list.append(new_task)
    return new_task


def remove_task(task_list: List[Dict[str, Any]], task_id: int) -> bool:
    """
    Remove a task from the list by its id.

    Parameters:
        task_list: The list that holds all tasks.
        task_id: The unique identifier of the task to remove.

    Returns:
        True if a task was removed, False otherwise.
    """
    for i, task in enumerate(task_list):
        if task["id"] == task_id:
            del task_list[i]
            return True
    return False


def update_task_name(task_list: List[Dict[str, Any]], task_id: int, new_name: str) -> bool:
    """
    Update the name of an existing task.

    Parameters:
        task_list: The list that holds all tasks.
        task_id: The unique identifier of the task to update.
        new_name: The new name/description for the task.

    Returns:
        True if the task was found and updated, False otherwise.
    """
    for task in task_list:
        if task["id"] == task_id:
            task["name"] = new_name
            return True
    return False


def mark_task_completed(task_list: List[Dict[str, Any]], task_id: int) -> bool:
    """
    Mark a task as completed.

    Parameters:
        task_list: The list that holds all tasks.
        task_id: The unique identifier of the task to mark as completed.

    Returns:
        True if the task was found and marked, False otherwise.
    """
    for task in task_list:
        if task["id"] == task_id:
            task["completed"] = True
            return True
    return False


def get_task(task_list: List[Dict[str, Any]], task_id: int) -> Dict[str, Any]:
    """
    Retrieve a task by its id.

    Parameters:
        task_list: The list that holds all tasks.
        task_id: The unique identifier of the task to retrieve.

    Returns:
        The task dictionary if found, otherwise an empty dictionary.
    """
    for task in task_list:
        if task["id"] == task_id:
            return task
    return {}


def list_tasks(task_list: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Return a shallow copy of the current task list.

    Parameters:
        task_list: The list that holds all tasks.

    Returns:
        A list of task dictionaries.
    """
    return task_list.copy()