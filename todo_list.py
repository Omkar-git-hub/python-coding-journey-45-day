import os

def add_task(task, file_path='todo_list.txt'):
    """
    Adds a new task to the todo list file.
    The task is stored in the format: <task>::False
    indicating that it is not completed.
    """
    with open(file_path, 'a') as f:
        f.write(f"{task}::False\n")

def display_all_tasks(file_path='todo_list.txt'):
    """
    Returns a list of tuples representing all tasks.
    Each tuple contains (task_description, completed_bool).
    """
    tasks = []
    if not os.path.exists(file_path):
        return tasks
    with open(file_path, 'r') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if '::' in line:
                description, status = line.rsplit('::', 1)
                completed = status.strip().lower() == 'true'
                tasks.append((description, completed))
    return tasks

def mark_task_completed(task_index, file_path='todo_list.txt'):
    """
    Marks the task at the given zero‑based index as completed.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"{file_path} does not exist")
    with open(file_path, 'r') as f:
        lines = f.readlines()
    if task_index < 0 or task_index >= len(lines):
        raise IndexError("Task index out of range")
    line = lines[task_index].strip()
    if '::' in line:
        description, _ = line.rsplit('::', 1)
        lines[task_index] = f"{description}::True\n"
    else:
        # If the line does not follow the expected format, treat it as a plain task
        lines[task_index] = f"{line}::True\n"
    with open(file_path, 'w') as f:
        f.writelines(lines)

def clear_completed_tasks(file_path='todo_list.txt'):
    """
    Removes all tasks that are marked as completed from the todo list file.

    The todo list file stores each task on a separate line in the format:
        <task_description>::<status>

    where <status> is either 'True' (completed) or 'False' (pending).

    If the file does not exist, the function does nothing.
    """
    if not os.path.exists(file_path):
        # Nothing to clear if the file does not exist
        return

    with open(file_path, 'r') as f:
        lines = f.readlines()

    # Keep only lines where the status is not True
    remaining_lines = []
    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        if '::' in stripped:
            _, status = stripped.rsplit('::', 1)
            if status.strip().lower() == 'true':
                # Skip completed tasks
                continue
        remaining_lines.append(line)

    # Overwrite the file with the filtered list
    with open(file_path, 'w') as f:
        f.writelines(remaining_lines)