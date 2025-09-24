import tkinter as tk
from tkinter import messagebox

class ToDoList:
    def _init_(self, root):
        self.root = root
        self.tasks = []
        self.task_number = 0

        self.task_entry = tk.Entry(root, width=40)
        self.task_entry.pack()

        self.add_task_button = tk.Button(root, text="Add Task", command=self.add_task)
        self.add_task_button.pack()

        self.task_list = tk.Listbox(root)
        self.task_list.pack()

        self.complete_task_button = tk.Button(root, text="Complete Task", command=self.complete_task)
        self.complete_task_button.pack()

        self.delete_task_button = tk.Button(root, text="Delete Task", command=self.delete_task)
        self.delete_task_button.pack()

    def add_task(self):
        task = self.task_entry.get()
        if task:
            self.tasks.append(task)
            self.task_list.insert(tk.END, task)
            self.task_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Warning", "Task cannot be empty.")

    def complete_task(self):
        try:
            task_index = self.task_list.curselection()[0]
            self.task_list.delete(task_index)
            self.tasks.pop(task_index)
            messagebox.showinfo("Info", "Task completed.")
        except IndexError:
            messagebox.showwarning("Warning", "Select a task to complete.")

    def delete_task(self):
        try:
            task_index = self.task_list.curselection()[0]
            self.task_list.delete(task_index)
            self.tasks.pop(task_index)
            messagebox.showinfo("Info", "Task deleted.")
        except IndexError:
            messagebox.showwarning("Warning", "Select a task to delete.")

def main():
    root = tk.Tk()
    root.title("To-Do List")
    todo = ToDoList(root)
    root.mainloop()

if '_name_' == "_main_":
    main()