# ============================================
#        SMART TASK MANAGER PRO ULTRA
# ============================================
# Features:
# ✔ Add Tasks
# ✔ Delete Tasks
# ✔ Mark Complete
# ✔ Progress Bar
# ✔ Task Counter
# ✔ Dark Modern UI
# ✔ Search Tasks
# ✔ Suggested Tasks
# ✔ Real-Time Clock
# ✔ Professional Layout
# ============================================

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

# ---------- MAIN WINDOW ----------
root = tk.Tk()
root.title("SMART TASK MANAGER PRO ULTRA")
root.geometry("950x700")
root.config(bg="#121224")
root.resizable(False, False)

# ---------- VARIABLES ----------
tasks = []

# ---------- FUNCTIONS ----------

def update_clock():
    current_time = datetime.now().strftime("%A | %d-%m-%Y | %I:%M:%S %p")
    clock_label.config(text=current_time)
    root.after(1000, update_clock)

def update_progress():
    total = len(tasks)

    completed = 0
    for task in tasks:
        if "✔" in task:
            completed += 1

    if total == 0:
        progress["value"] = 0
        percentage_label.config(text="0% Completed")
    else:
        value = (completed / total) * 100
        progress["value"] = value
        percentage_label.config(text=f"{int(value)}% Completed")

    stats_label.config(
        text=f"Total Tasks: {total}   |   Completed: {completed}"
    )

def add_task():
    task = task_entry.get()

    if task.strip() == "":
        messagebox.showwarning("Warning", "Task cannot be empty!")
        return

    listbox.insert(tk.END, "📝 " + task)
    tasks.append(task)

    task_entry.delete(0, tk.END)
    update_progress()

def delete_task():
    try:
        selected = listbox.curselection()[0]

        listbox.delete(selected)
        tasks.pop(selected)

        update_progress()

    except:
        messagebox.showwarning("Warning", "Select a task first!")

def mark_done():
    try:
        selected = listbox.curselection()[0]

        task = listbox.get(selected)

        if "✔" not in task:
            new_task = "✔ " + task

            listbox.delete(selected)
            listbox.insert(selected, new_task)

            tasks[selected] = new_task

        update_progress()

    except:
        messagebox.showwarning("Warning", "Select a task first!")

def search_task():
    keyword = search_entry.get().lower()

    listbox.delete(0, tk.END)

    for task in tasks:
        if keyword in task.lower():
            listbox.insert(tk.END, task)

def refresh_tasks():
    listbox.delete(0, tk.END)

    for task in tasks:
        listbox.insert(tk.END, task)

def add_suggested(task):
    task_entry.delete(0, tk.END)
    task_entry.insert(0, task)

# ---------- TITLE ----------
title = tk.Label(
    root,
    text="📋 SMART TASK MANAGER PRO ULTRA",
    font=("Montserrat", 24, "bold"),
    bg="#121224",
    fg="white"
)
title.pack(pady=15)

# ---------- CLOCK ----------
clock_label = tk.Label(
    root,
    font=("Arial", 12, "bold"),
    bg="#121224",
    fg="#00FFCC"
)
clock_label.pack()

update_clock()

# ---------- INPUT FRAME ----------
input_frame = tk.Frame(root, bg="#121224")
input_frame.pack(pady=20)

task_entry = tk.Entry(
    input_frame,
    width=40,
    font=("Arial", 14),
    bd=3,
    relief="flat"
)
task_entry.grid(row=0, column=0, padx=10)

add_btn = tk.Button(
    input_frame,
    text="➕ Add Task",
    bg="#00E676",
    fg="black",
    font=("Arial", 12, "bold"),
    width=12,
    command=add_task
)
add_btn.grid(row=0, column=1, padx=5)

delete_btn = tk.Button(
    input_frame,
    text="❌ Delete",
    bg="#FF5252",
    fg="white",
    font=("Arial", 12, "bold"),
    width=10,
    command=delete_task
)
delete_btn.grid(row=0, column=2, padx=5)

done_btn = tk.Button(
    input_frame,
    text="✔ Complete",
    bg="#FFC107",
    fg="black",
    font=("Arial", 12, "bold"),
    width=12,
    command=mark_done
)
done_btn.grid(row=0, column=3, padx=5)

# ---------- SEARCH ----------
search_frame = tk.Frame(root, bg="#121224")
search_frame.pack()

search_entry = tk.Entry(
    search_frame,
    width=30,
    font=("Arial", 12)
)
search_entry.grid(row=0, column=0, padx=10)

search_btn = tk.Button(
    search_frame,
    text="🔍 Search",
    bg="#29B6F6",
    fg="white",
    font=("Arial", 11, "bold"),
    command=search_task
)
search_btn.grid(row=0, column=1)

refresh_btn = tk.Button(
    search_frame,
    text="🔄 Refresh",
    bg="#AB47BC",
    fg="white",
    font=("Arial", 11, "bold"),
    command=refresh_tasks
)
refresh_btn.grid(row=0, column=2, padx=10)

# ---------- TASK LIST ----------
list_frame = tk.Frame(root, bg="#121224")
list_frame.pack(pady=20)

scrollbar = tk.Scrollbar(list_frame)

listbox = tk.Listbox(
    list_frame,
    width=70,
    height=15,
    font=("Consolas", 13),
    bg="#1E1E2F",
    fg="white",
    selectbackground="#00C853",
    bd=4,
    relief="flat",
    yscrollcommand=scrollbar.set
)

scrollbar.config(command=listbox.yview)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

listbox.pack()

# ---------- PROGRESS SECTION ----------
progress_frame = tk.Frame(root, bg="#121224")
progress_frame.pack(pady=15)

progress = ttk.Progressbar(
    progress_frame,
    orient="horizontal",
    length=500,
    mode="determinate"
)
progress.pack()

percentage_label = tk.Label(
    progress_frame,
    text="0% Completed",
    font=("Arial", 12, "bold"),
    bg="#121224",
    fg="white"
)
percentage_label.pack(pady=5)

stats_label = tk.Label(
    progress_frame,
    text="Total Tasks: 0 | Completed: 0",
    font=("Arial", 11),
    bg="#121224",
    fg="#BBBBBB"
)
stats_label.pack()

# ---------- SUGGESTED TASKS ----------
suggested_frame = tk.LabelFrame(
    root,
    text="💡 Suggested Tasks",
    font=("Arial", 12, "bold"),
    bg="#121224",
    fg="white",
    padx=10,
    pady=10
)
suggested_frame.pack(pady=20)

suggestions = [
    "Study Python for 1 hour",
    "Complete DevOps practice",
    "Build React project",
    "Drink 8 glasses of water",
    "Go for a walk",
    "Read 10 pages of a book",
    "Practice DSA questions",
    "Work on internship task"
]

for item in suggestions:
    btn = tk.Button(
        suggested_frame,
        text=item,
        width=40,
        anchor="w",
        bg="#1E1E2F",
        fg="white",
        relief="flat",
        font=("Arial", 10),
        command=lambda t=item: add_suggested(t)
    )
    btn.pack(pady=3)

# ---------- FOOTER ----------
footer = tk.Label(
    root,
    text="Developed by Ahmed Mursaleen 🚀",
    font=("Arial", 10, "italic"),
    bg="#121224",
    fg="#777777"
)
footer.pack(side="bottom", pady=10)

# ---------- RUN ----------
root.mainloop()