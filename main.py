from task_manager import TaskManager

def main():
    manager = TaskManager()

    while True:
        print("\n1. Add Task")
        print("2. Complete Task")
        print("3. List Tasks")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            title = input("Enter task title: ")
            manager.add_task(title)
            print("Task added.")

        elif choice == "2":
            index = int(input("Enter task index: "))
            manager.complete_task(index)
            print("Task completed.")

        elif choice == "3":
            tasks = manager.list_tasks()
            for i, task in enumerate(tasks):
                print(f"{i}. {task}")

        elif choice == "4":
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()