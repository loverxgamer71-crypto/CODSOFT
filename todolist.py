# Simple To-Do List Application

# Initialize an empty list to store tasks
tasks = []

def show_menu():
    print("\n===== TO-DO LIST MENU =====")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")

while True:
    show_menu()
    choice = input("Enter your choice (1-5): ")

    if choice == '1':
        print("\nYour To-Do List:")
        if not tasks:
            print("No tasks found!")
        else:
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

    elif choice == '2':
        task = input("Enter a new task: ")
        tasks.append(task)
        print("Task added successfully!")

    elif choice == '3':
        if not tasks:
            print("No tasks to update!")
        else:
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")
            task_num = int(input("Enter task number to update: "))
            if 1 <= task_num <= len(tasks):
                new_task = input("Enter the updated task: ")
                tasks[task_num - 1] = new_task
                print("Task updated successfully!")
            else:
                print("Invalid task number!")

    elif choice == '4':
        if not tasks:
            print("No tasks to delete!")
        else:
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")
            task_num = int(input("Enter task number to delete: "))
            if 1 <= task_num <= len(tasks):
                deleted_task = tasks.pop(task_num - 1)
                print(f"Task '{deleted_task}' deleted successfully!")
            else:
                print("Invalid task number!")

    elif choice == '5':
        print("Exiting... Have a productive day!")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 5.")