import tkinter as tk
from tkinter import messagebox
from data_manager import TaskDataManager
from analytics import TaskAnalytics

class TaskManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Task Manager Pro")
        self.root.geometry("500x450")

        self.data_manager = TaskDataManager()
        self.build_ui()
        self.refresh_tasks()

    def build_ui(self):
        tk.Label(self.root, text="Task Name", font=("Arial", 10)).pack(pady=5)
        self.task_entry = tk.Entry(self.root, width=50)
        self.task_entry.pack()

        tk.Button(self.root, text="Add Task", width=20, command=self.add_task).pack(pady=5)
        tk.Button(self.root, text="Mark Completed", width=20, command=self.complete_task).pack(pady=5)
        tk.Button(self.root, text="Show Analytics", width=20, command=self.show_analytics).pack(pady=5)

        self.task_list = tk.Listbox(self.root, width=70, height=12)
        self.task_list.pack(pady=10)

    def refresh_tasks(self):
        self.task_list.delete(0, tk.END)
        df = self.data_manager.load_tasks()
        for i, row in df.iterrows():
            self.task_list.insert(
                tk.END,
                f"{i+1}. {row['Task']} | {row['Status']} | Created: {row['Created_Date']}"
            )

    def add_task(self):
        task = self.task_entry.get().strip()
        if not task:
            messagebox.showwarning("Validation Error", "Task cannot be empty")
            return
        self.data_manager.add_task(task)
        self.task_entry.delete(0, tk.END)
        self.refresh_tasks()

    def complete_task(self):
        selection = self.task_list.curselection()
        if not selection:
            messagebox.showwarning("Selection Error", "Select a task first")
            return
        self.data_manager.complete_task(selection[0])
        self.refresh_tasks()

    def show_analytics(self):
        df = self.data_manager.load_tasks()
        analytics = TaskAnalytics(df).summary()
        messagebox.showinfo(
            "Productivity Analytics",
            f"""
Total Tasks: {analytics['total']}
Completed: {analytics['completed']}
Pending: {analytics['pending']}
Completion Rate: {analytics['completion_rate']}%
"""
        )

if __name__ == "__main__":
    root = tk.Tk()
    app = TaskManagerApp(root)
    root.mainloop()
