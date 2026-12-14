# todo_list.py

"""
A simple module to manage a todo list with tasks and their completion status.
"""

# Global list to store tasks. Each task is represented as a dictionary:
# {
#     "task": <task description>,
#     "completed": <bool>
# }
tasks = []


def add_task(task_description):
    """
    Add a new task to the todo list.

    Parameters
    ----------
    task_description : str
        The description of the task to add.

    Returns
    -------
    None
    """
    tasks.append({"task": task_description, "completed": False})


def remove_task(task_description):
    """
    Remove a task from the todo list by its description.

    Parameters
    ----------
    task_description : str
        The description of the task to remove.

    Returns
    -------
    None
    """
    global tasks
    tasks = [t for t in tasks if t["task"] != task_description]


def mark_task_completed(task_description):
    """
    Mark a task as completed.

    Parameters
    ----------
    task_description : str
        The description of the task to mark as completed.

    Returns
    -------
    None
    """
    for t in tasks:
        if t["task"] == task_description:
            t["completed"] = True
            break


def list_tasks():
    """
    Print all tasks with their completion status.

    Returns
    -------
    None
    """
    for t in tasks:
        status = "✓" if t["completed"] else "✗"
        print(f"{status} {t['task']}")


def count_completed_tasks():
    """
    Count the number of tasks that have been marked as completed.

    Returns
    -------
    int
        The number of completed tasks.
    """
    return sum(1 for t in tasks if t.get("completed"))


# If this module is run directly, demonstrate basic functionality.
if __name__ == "__main__":
    add_task("Write unit tests")
    add_task("Implement feature X")
    add_task("Refactor code")
    mark_task_completed("Write unit tests")
    print("All tasks:")
    list_tasks()
    print(f"\nCompleted tasks count: {count_completed_tasks()}")