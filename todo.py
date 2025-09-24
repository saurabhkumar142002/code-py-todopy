class ToDoList:
    def _init_(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append({"task": task, "completed": False})
        print(f"Task '{task}' added.")

    def view_tasks(self):
        if not self.tasks:
            print("No tasks.")
        else:
            for index, task in enumerate(self.tasks, start=1):
                status = "Completed" if task["completed"] else "Not Completed"
                print(f"{index}. {task['task']} - {status}")

    def complete_task(self, task_number):
        try:
            task_number = int(task_number)
            if task_number > 0 and task_number <= len(self.tasks):
                self.tasks[task_number - 1]["completed"] = True
                print(f"Task {task_number} marked as completed.")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Invalid input. Please enter a number.")

    def delete_task(self, task_number):
        try:
            task_number = int(task_number)
            if task_number > 0 and task_number <= len(self.tasks):
                del self.tasks[task_number - 1]
                print(f"Task {task_number} deleted.")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def main():
    todo = ToDoList()
    while True:
        print("\n1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            task = input("Enter task: ")
            todo.add_task(task)
        elif choice == "2":
            todo.view_tasks()
        elif choice == "3":
            task_number = input("Enter task number to complete: ")
            todo.complete_task(task_number)
        elif choice == "4":
            task_number = input("Enter task number to delete: ")
            todo.delete_task(task_number)
        elif choice == "5":
            break
        else:
            print("Invalid option. Please choose a valid option.")

if '_name_' == "_main_":
    main()