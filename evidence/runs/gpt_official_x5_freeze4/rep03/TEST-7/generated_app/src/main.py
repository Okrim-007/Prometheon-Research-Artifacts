from src.database import init_db
from src.ui import run_ui


def main():
    init_db()
    run_ui()


if __name__ == "__main__":
    main()
