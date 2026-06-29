"""Task manager CLI for adding, completing, and deleting tasks."""

import logic

FILEPATH = "storage.txt"

while True:
    print("""
        1. Add Task
        2. View Task
        3. Mark a Task Complete
        4. Delete Task
        5. Exit
        """)
    try:
        ch = int(input("Enter your choice : "))
    except ValueError:
        print("Enter valid choice")
        continue

    if ch == 1:
        task = input("Enter your task : ")
        try:
            logic.addTask(FILEPATH, task)
            print("Task added successfully")
        except ValueError:
            print("Please input correct value")
        except KeyError:
            print("Task already exists")
    elif ch == 2:
        logic.viewTask(FILEPATH)
    elif ch == 3:
        task = input("Enter your task : ")
        try:
            logic.markComplete(FILEPATH, task)
            print("Task Completed successfully")
        except ValueError:
            print("Enter valid task")
        except NameError:
            print("Task is already completed")
        except KeyError:
            print("Task doesn't exist")
        except EOFError:
            print("No tasks present")
    elif ch == 4:
        task = input("Enter your task : ")
        try:
            logic.deleteTask(FILEPATH, task)
            print("Task deleted successfully")
        except KeyError:
            print("Task doesn't exist")
        except ValueError:
            print("Enter valid task")

    elif ch == 5:
        break
