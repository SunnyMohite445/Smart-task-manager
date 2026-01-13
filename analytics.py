class TaskAnalytics:
    def __init__(self, dataframe):
        self.df = dataframe

    def summary(self):
        total = len(self.df)
        completed = len(self.df[self.df["Status"] == "Completed"])
        pending = total - completed
        completion_rate = (completed / total * 100) if total > 0 else 0

        return {
            "total": total,
            "completed": completed,
            "pending": pending,
            "completion_rate": round(completion_rate, 2)
        }
