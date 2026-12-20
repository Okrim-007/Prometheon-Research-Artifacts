from src.app import Application
from src.database import Database

def main():
    db = Database()
    app = Application()
    app.run()

if __name__ == "__main__":
    main()
