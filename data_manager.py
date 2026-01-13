import pandas as pd
from datetime import datetime
import os

FILE_NAME = "tasks.csv"

class TaskDataManager:
    def __init__(self):
        if not os.path.exists(FILE_NAME):
            df = pd.DataFrame(columns=["Task", "Status", "Created_Date", "Completed_Date"])
            df.to_csv(FILE_NAME, index=False)

    def load_tasks(self):
        return pd.read_csv(FILE_NAME)

    def save_tasks(self, df):
        df.to_csv(FILE_NAME, index=False)

    def add_task(self, task):
        df = self.load_tasks()
        new_task = {
            "Task": task,
            "Status": "Pending",
            "Created_Date": datetime.now().strftime("%Y-%m-%d"),
            "Completed_Date": ""
        }
        df = pd.concat([df, pd.DataFrame([new_task])], ignore_index=True)
        self.save_tasks(df)

    def complete_task(self, index):
        df = self.load_tasks()
        df.at[index, "Status"] = "Completed"
        df.at[index, "Completed_Date"] = datetime.now().strftime("%Y-%m-%d")
        self.save_tasks(df)
