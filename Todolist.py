import tkinter as tk
from tkinter import messagebox
import json
import os


class TaskManager:
    FILE_NAME = "tasks.json"

    def __init__(self):
        self.tasks = []
        self.load_tasks()

    def add_task(self, task):
        if task.strip():
            self.tasks.append(task)
            self.save_tasks()

    def delete_task(self, index):
        if 0 <= index < len(self.tasks):
            del self.tasks[index]
            self.save_tasks()

    def load_tasks(self):
        if os.path.exists(self.FILE_NAME):
            try:
                with open(self.FILE_NAME, "r") as file:
                    self.tasks = json.load(file)
            except Exception:
                self.tasks = []

    def save_tasks(self):
        with open(self.FILE_NAME, "w") as file:
            json.dump(self.tasks, file, indent=4)


class TodoApp(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Professional To-Do Manager")
        self.geometry("420x450")
        self.resizable(False, False)

        self.task_manager = TaskManager()

        self.create_widgets()
        self.load_tasks_into_listbox()

    def create_widgets(self):

        title = tk.Label(
            self,
            text="To-Do List",
            font=("Arial", 20, "bold")
        )
        title.pack(pady=10)

        input_frame = tk.Frame(self)
        input_frame.pack(pady=10)

        self.task_entry = tk.Entry(
            input_frame,
            width=28,
            font=("Arial", 12)
        )
        self.task_entry.pack(side=tk.LEFT, padx=5)

        add_btn = tk.Button(
            input_frame,
            text="Add",
            width=8,
            command=self.add_task
        )
        add_btn.pack(side=tk.LEFT)

        list_frame = tk.Frame(self)
        list_frame.pack(pady=10)

        scrollbar = tk.Scrollbar(list_frame)

        self.task_listbox = tk.Listbox(
            list_frame,
            width=40,
            height=12,
            font=("Arial", 11),
            yscrollcommand=scrollbar.set
        )

        scrollbar.config(command=self.task_listbox.yview)

        self.task_listbox.pack(side=tk.LEFT)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        button_frame = tk.Frame(self)
        button_frame.pack(pady=10)

        delete_btn = tk.Button(
            button_frame,
            text="Delete Selected",
            width=15,
            command=self.delete_task
        )
        delete_btn.grid(row=0, column=0, padx=5)

        clear_btn = tk.Button(
            button_frame,
            text="Clear All",
            width=15,
            command=self.clear_all_tasks
        )
        clear_btn.grid(row=0, column=1, padx=5)

    def load_tasks_into_listbox(self):
        self.task_listbox.delete(0, tk.END)
        for task in self.task_manager.tasks:
            self.task_listbox.insert(tk.END, task)

    def add_task(self):
        task = self.task_entry.get()

        if not task.strip():
            messagebox.showwarning("Warning", "Task cannot be empty.")
            return

        self.task_manager.add_task(task)
        self.load_tasks_into_listbox()
        self.task_entry.delete(0, tk.END)

    def delete_task(self):
        try:
            selected_index = self.task_listbox.curselection()[0]
        except IndexError:
            messagebox.showwarning("Warning", "Select a task first.")
            return

        self.task_manager.delete_task(selected_index)
        self.load_tasks_into_listbox()

    def clear_all_tasks(self):
        confirm = messagebox.askyesno(
            "Confirm",
            "Are you sure you want to delete all tasks?"
        )

        if confirm:
            self.task_manager.tasks = []
            self.task_manager.save_tasks()
            self.load_tasks_into_listbox()


if __name__ == "__main__":
    app = TodoApp()
    app.mainloop()