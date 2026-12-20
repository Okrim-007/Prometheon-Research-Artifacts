from src.task_store import TaskStore, Task
from typing import List

class TaskManager:
    def __init__(self, db_path: str = "tasks.db"):
        self.store = TaskStore(db_path)
    
    def add_task(self, title: str, description: str = "") -> Task:
        return self.store.add_task(title, description)
    
    def list_tasks(self) -> List[Task]:
        return self.store.get_all_tasks()
    
    def mark_complete(self, task_id: int) -> bool:
        return self.store.mark_complete(task_id)
    
    def delete_task(self, task_id: int) -> bool:
        return self.store.delete_task(task_id)
    
    def get_task(self, task_id: int) -> Task:
        return self.store.get_task(task_id)
    
    def close(self):
        self.store.close()
