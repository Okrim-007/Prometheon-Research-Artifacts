from src.database import Database
from src.cli import CommandLineInterface

def main():
    db = Database("documents.db")
    cli = CommandLineInterface(db)
    cli.run()

if __name__ == "__main__":
    main()
