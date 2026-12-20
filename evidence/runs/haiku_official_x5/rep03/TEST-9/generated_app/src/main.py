from src.database import Database
from src.cli import CLIHandler

def main() -> None:
    """Application entry point."""
    db = Database("app.db")
    cli = CLIHandler(db)
    
    try:
        cli.run()
    finally:
        db.close()

if __name__ == "__main__":
    main()
