from src.app import Application
from src.database import Database

def main():
    app = Application(db_path="app.db")
    try:
        app.run()
    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user.")
    finally:
        app.close()

if __name__ == "__main__":
    main()
