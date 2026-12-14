from todo_manager import TodoManager


todo = TodoManager()


def show_menu():
    print("\n================================ - main.py:8")
    print("TODO MANAGEMENT SYSTEM - main.py:9")
    print("================================ - main.py:10")
    print("1. Add Task - main.py:11")
    print("2. View Tasks - main.py:12")
    print("3. Complete Task - main.py:13")
    print("4. Update Task - main.py:14")
    print("5. Delete Task - main.py:15")
    print("6. Exit - main.py:16")
    print("================================ - main.py:17")


while True:

    show_menu()

    choice = input("Enter your choice: ")

    try:

        if choice == "1":

            task_name = input("Enter task name: ")
            category = input("Enter category: ")

            if task_name.strip() == "":
                print("Task name cannot be empty. - main.py:34")
            else:
                todo.add_task(task_name, category)

        elif choice == "2":

            todo.view_tasks()

        elif choice == "3":

            task_id = int(input("Enter task ID: "))
            todo.complete_task(task_id)

        elif choice == "4":

            task_id = int(input("Enter task ID: "))
            new_name = input("Enter new task name: ")

            if new_name.strip() == "":
                print("Task name cannot be empty. - main.py:53")
            else:
                todo.update_task(task_id, new_name)

        elif choice == "5":

            task_id = int(input("Enter task ID: "))
            todo.delete_task(task_id)

        elif choice == "6":

            print("\nThank you for using Todo Management System! - main.py:64")
            break

        else:

            print("\nInvalid choice. Please try again. - main.py:69")

    except ValueError:
        print("\nPlease enter a valid number. - main.py:72")

    except Exception as e:
        print("Something went wrong: - main.py:75", e)