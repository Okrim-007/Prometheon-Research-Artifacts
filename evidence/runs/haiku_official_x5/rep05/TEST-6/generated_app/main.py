from src.database import init_database
from src.cli import run_cli

def main():
    init_database()
    run_cli()

if __name__ == "__main__":
    main()
