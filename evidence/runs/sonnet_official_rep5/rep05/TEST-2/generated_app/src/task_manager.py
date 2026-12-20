from src.database import Database
from typing import List, Dict


class TaskManager:
    def __init__(self, database: Database):
        self.database = database

    def add_task(self, title: str) -> bool:
        if not title or not title.strip():
            return False
        title = title.strip()
        self.database.add_task(title)
        return True

    def list_tasks(self) -> List[Dict[str, any]]:
        return self.database.get_all_tasks()
