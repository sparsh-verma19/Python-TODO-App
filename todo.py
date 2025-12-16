# Simple To-Do App in Python

tasks = []

def show_tasks():
    print("\nYour Tasks:")
    if len(tasks) == 0:
        print("No tasks yet.")
    else:
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

def add_task():
    task = input("Enter a new task: ")
    tasks.append(task)
    print("Task added!")

def delete_task():
    show_tasks()
    if len(tasks) == 0:
        return
    task_no = int(input("Enter task number to delete: "))
    if 1 <= task_no <= len(tasks):
        removed = tasks.pop(task_no-1)
        print(f"Removed task: {removed}")
    else:
        print("Invalid number!")

while True:
    print("\nMenu:\n1. Show Tasks\n2. Add Task\n3. Delete Task\n4. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        show_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        delete_task()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")