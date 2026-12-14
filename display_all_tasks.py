def display_all_tasks():
    """
    Displays all tasks from the todo list.
    """
    from todo_list import get_all_tasks

    tasks = get_all_tasks()

    if not tasks:
        print("No tasks found.")
        return

    print("All Tasks:")
    print("-" * 30)
    for i, task in enumerate(tasks, 1):
        status = "Completed" if task.get("completed", False) else "Pending"
        print(f"{i}. {task['description']} [{status}]")
    print("-" * 30)


if __name__ == "__main__":
    display_all_tasks()