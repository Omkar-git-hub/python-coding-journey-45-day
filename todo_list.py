class TodoList:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append({"task": task, "completed": False})

    def complete_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index]["completed"] = True
            return True
        return False

    def remove_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks.pop(index)
            return True
        return False

    def display_tasks(self):
        if not self.tasks:
            print("No tasks available.")
            return
        for i, task in enumerate(self.tasks):
            status = "Completed" if task["completed"] else "Pending"
            print(f"{i + 1}. {task['task']} [{status}]")

    def count_pending_tasks(self):
        return sum(1 for task in self.tasks if not task["completed"])

    def count_completed_tasks(self):
        return sum(1 for task in self.tasks if task["completed"])

    def count_total_tasks(self):
        return len(self.tasks)


if __name__ == "__main__":
    todo = TodoList()
    todo.add_task("Learn Python")
    todo.add_task("Build a project")
    todo.add_task("Write tests")
    todo.complete_task(0)

    print("All Tasks:")
    todo.display_tasks()
    print(f"\nTotal tasks: {todo.count_total_tasks()}")
    print(f"Pending tasks: {todo.count_pending_tasks()}")
    print(f"Completed tasks: {todo.count_completed_tasks()}")