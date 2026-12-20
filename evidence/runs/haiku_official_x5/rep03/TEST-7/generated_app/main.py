from src.database import Database
from src.ui import run_interactive_session

def main():
    db = Database()
    try:
        run_interactive_session(db)
    finally:
        db.close()

if __name__ == '__main__':
    main()
