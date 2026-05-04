import json
import os

FILE_NAME = "tasks.json"

def load_tasks():
    """Loads tasks from the JSON file with error handling for empty/corrupt files."""
    if not os.path.exists(FILE_NAME):
        return []
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, ValueError):
        # Returns an empty list if the file is empty or corrupted
        return []

def save_tasks(tasks):
    """Saves the current task list to the JSON file."""
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

def show_tasks(tasks):
    """Displays the list of tasks."""
    if not tasks:
        print("\n--- No tasks found ---\n")
        return False

    print("\nYour Tasks:")
    for i, task in enumerate(tasks, 1):
        status = "✓" if task["done"] else " "
        print(f"{i}. [{status}] {task['task']}")
    print()
    return True

def add_task(tasks):
    """Adds a new task to the list."""
    task_name = input("Enter new task: ").strip()
    if task_name:
        tasks.append({"task": task_name, "done": False})
        save_tasks(tasks)
        print("Task added.\n")
    else:
        print("Task name cannot be empty.\n")

def delete_task(tasks):
    """Deletes a task by its list index."""
    if not show_tasks(tasks):
        return

    try:
        user_input = input("Enter task number to delete (or 'q' to cancel): ")
        if user_input.lower() == 'q':
            return
            
        index = int(user_input) - 1
        if 0 <= index < len(tasks):
            removed = tasks.pop(index)
            save_tasks(tasks)
            print(f"Deleted: {removed['task']}\n")
        else:
            print("Error: Task number out of range.\n")
    except ValueError:
        print("Error: Please enter a valid number.\n")

def mark_done(tasks):
    """Marks a specific task as complete."""
    if not show_tasks(tasks):
        return

    try:
        user_input = input("Enter task number to mark complete (or 'q' to cancel): ")
        if user_input.lower() == 'q':
            return

        index = int(user_input) - 1
        if 0 <= index < len(tasks):
            tasks[index]["done"] = True
            save_tasks(tasks)
            print("Task marked as complete.\n")
        else:
            print("Error: Task number out of range.\n")
    except ValueError:
        print("Error: Please enter a valid number.\n")

def main():
    tasks = load_tasks()

    while True:
        print("=== TO-DO LIST ===")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Delete Task")
        print("4. Mark Task as Complete")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            mark_done(tasks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please pick 1-5.\n")

if __name__ == "__main__":
    main()
