from src.database import Database
from src.app import Application

if __name__ == '__main__':
    db = Database()
    db.init_database()
    app = Application(db)
    app.run()
