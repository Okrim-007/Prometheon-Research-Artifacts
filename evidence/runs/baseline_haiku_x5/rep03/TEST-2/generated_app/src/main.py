import sqlite3
import sys
from pathlib import Path
from datetime import datetime

DB_PATH = Path.home() / "tasks.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            created_at TEXT NOT NULL,
            completed INTEGER DEFAULT 0
        )
    """)
    conn.commit()
    conn.close()

def add_task(title):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    created_at = datetime.now().isoformat()
    cursor.execute(
        "INSERT INTO tasks (title, created_at) VALUES (?, ?)",
        (title, created_at)
    )
    conn.commit()
    task_id = cursor.lastrowid
    conn.close()
    print(f"Task added with ID {task_id}: {title}")

def list_tasks():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, created_at, completed FROM tasks ORDER BY id DESC")
    tasks = cursor.fetchall()
    conn.close()
    
    if not tasks:
        print("No tasks found.")
        return
    
    print("\n--- Tasks ---")
    for task_id, title, created_at, completed in tasks:
        status = "[✓]" if completed else "[ ]"
        print(f"{status} ID {task_id}: {title} (created: {created_at})")
    print()

def complete_task(task_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("UPDATE tasks SET completed = 1 WHERE id = ?", (task_id,))
    conn.commit()
    if cursor.rowcount > 0:
        print(f"Task {task_id} marked as completed.")
    else:
        print(f"Task {task_id} not found.")
    conn.close()

def main():
    init_db()
    
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python main.py add <task_title>")
        print("  python main.py list")
        print("  python main.py complete <task_id>")
        return
    
    command = sys.argv[1]
    
    if command == "add" and len(sys.argv) > 2:
        task_title = " ".join(sys.argv[2:])
        add_task(task_title)
    elif command == "list":
        list_tasks()
    elif command == "complete" and len(sys.argv) > 2:
        try:
            task_id = int(sys.argv[2])
            complete_task(task_id)
        except ValueError:
            print("Task ID must be a number.")
    else:
        print("Unknown command or missing arguments.")

if __name__ == "__main__":
    main()
