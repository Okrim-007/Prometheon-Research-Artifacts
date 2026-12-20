from src.database import Database
from src.ui import ConsoleUI
import sys

def main():
    try:
        db = Database('app.db')
        ui = ConsoleUI(db)
        ui.main_menu()
    except KeyboardInterrupt:
        print("\nInterrupted by user")
        sys.exit(0)
    except Exception as e:
        print(f"Fatal error: {e}")
        sys.exit(1)
    finally:
        db.close()

if __name__ == '__main__':
    main()
