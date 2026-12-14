<code>
# todo_list.py

"""
A simple todo list manager.

This module provides basic functionality to add, remove, list, and mark tasks as completed.
Each task is represented as a dictionary with the following keys:
- id: a unique integer identifier
- description: a string describing the task
- completed: a boolean indicating whether the task has been completed
"""

# Global list to store tasks
tasks = []

def _generate_task_id() -> int:
    """
    Generate a unique task ID.

    Returns:
        int: A new unique task ID.
    """
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1

def add_task(description: str) -> int:
    """
    Add a new task to the todo list.

    Args:
        description (str): The description of the task.

    Returns:
        int: The ID of the newly added task.
    """
    task_id = _generate_task_id()
    tasks.append({"id": task_id, "description": description, "completed": False})
    return task_id

def remove_task(task_id: int) -> bool:
    """
    Remove a task from the todo list by its ID.

    Args:
        task_id (int): The ID of the task to remove.

    Returns:
        bool: True if the task was removed, False if not found.
    """
    global tasks
    initial_len = len(tasks)
    tasks = [t for t in tasks if t["id"] != task_id]
    return len(tasks) < initial_len

def list_tasks() -> list:
    """
    Retrieve the current list of tasks.

    Returns:
        list: A list of task dictionaries.
    """
    return tasks

def mark_task_completed(task_id: int) -> bool:
    """
    Mark a task as completed by its ID.

    Args:
        task_id (int): The ID of the task to mark as completed.

    Returns:
        bool: True if the task was found and marked, False otherwise.
    """
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            return True
    return False

def get_task(task_id: int):
    """
    Retrieve a single task by its ID.

    Args:
        task_id (int): The ID of the task to retrieve.

    Returns:
        dict or None: The task dictionary if found, otherwise None.
    """
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None

def clear_tasks() -> None:
    """
    Remove all tasks from the todo list.
    """
    global tasks
    tasks = []

# Example usage (uncomment to test manually)
# if __name__ == "__main__":
#     add_task("Write unit tests")
#     add_task("Review pull request")
#     print(list_tasks())
#     mark_task_completed(1)
#     print(list_tasks())
</code>