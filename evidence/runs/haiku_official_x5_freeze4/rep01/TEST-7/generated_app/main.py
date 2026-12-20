from src.database import Database
from src.app import Application

def main():
    db = Database("app.db")
    app = Application(db)
    try:
        app.run()
    finally:
        db.close()

if __name__ == "__main__":
    main()
