import os

TASK_FILE = "tasks.txt"

# Load tasks from file
def load_tasks():
    tasks = []
    if os.path.exists(TASK_FILE):
        with open(TASK_FILE, "r") as f:
            for line in f:
                task, status = line.strip().split("|")
                tasks.append({"task": task, "completed": status == "True"})
    return tasks

# Save tasks to file
def save_tasks(tasks):
    with open(TASK_FILE, "w") as f:
        for t in tasks:
            f.write(f"{t['task']}|{t['completed']}\n")

# Display tasks
def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks available.\n")
        return
    print("\n------ Your To-Do List ------")
    for i, t in enumerate(tasks, start=1):
        status = "✔ Done" if t['completed'] else "✗ Not Done"
        print(f"{i}. {t['task']}  --> {status}")
    print("------------------------------\n")

# Add a new task
def add_task(tasks):
    task = input("Enter new task: ")
    tasks.append({"task": task, "completed": False})
    save_tasks(tasks)
    print("Task added!\n")

# Mark task as completed
def mark_completed(tasks):
    show_tasks(tasks)
    num = int(input("Enter task number to mark complete: "))
    if 1 <= num <= len(tasks):
        tasks[num-1]['completed'] = True
        save_tasks(tasks)
        print("Marked as completed!\n")
    else:
        print("Invalid task number!\n")

# Edit task
def edit_task(tasks):
    show_tasks(tasks)
    num = int(input("Enter task number to edit: "))
    if 1 <= num <= len(tasks):
        new_text = input("Enter new task text: ")
        tasks[num-1]['task'] = new_text
        save_tasks(tasks)
        print("Task updated!\n")
    else:
        print("Invalid task number!\n")

# Delete task
def delete_task(tasks):
    show_tasks(tasks)
    num = int(input("Enter task number to delete: "))
    if 1 <= num <= len(tasks):
        tasks.pop(num-1)
        save_tasks(tasks)
        print("Task deleted!\n")
    else:
        print("Invalid task number!\n")

# Main program loop
def main():
    tasks = load_tasks()

    while True:
        print("==== TO-DO LIST MENU ====")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Mark as Completed")
        print("4. Edit Task")
        print("5. Delete Task")
        print("6. Exit")
        print("=========================")

        choice = input("Choose an option: ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            mark_completed(tasks)
        elif choice == "4":
            edit_task(tasks)
        elif choice == "5":
            delete_task(tasks)
        elif choice == "6":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.\n")

if __name__ == "__main__":
    main()
