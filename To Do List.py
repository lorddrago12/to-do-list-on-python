tasks = []

def viewTasks():
    if not tasks:
        print("No Tasks In The List.")
    else:
        print("Your Tasks:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

def addTask():
    task = input("Enter the task you want to add: ")
    tasks.append(task)
    print(f"Task '{task}' added to the list.")

def removeTask():
    task = input("Enter the task you want to remove: ")
    if task in tasks:
        tasks.remove(task)
        print(f"Task '{task}' removed from the list.")
    else:
        print(f"Task '{task}' not found in the list.")

if __name__ == "__main__":
    print("Welcome to the To-Do List App!")

    while True:
        print("\nPlease Select an Option From The Following Options:")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Remove Task")
        print("4. Exit")

        choice = input("Enter Your Choice (1-4): ")

        if choice == '1':
            viewTasks()

        elif choice == '2':
            addTask()

        elif choice == '3':
            removeTask()

        elif choice == '4':
            print("Exiting the To-Do List App. Goodbye!")
            break

        else:
            print("Invalid choice! Please enter a number between 1 and 4.")
