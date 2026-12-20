import sys
from src.ui.cli import CLIInterface
from src.persistence.db import Database
from src.persistence.schema import init_database

def main():
    init_database()
    db = Database()
    cli = CLIInterface(db)
    cli.run()

if __name__ == "__main__":
    main()
