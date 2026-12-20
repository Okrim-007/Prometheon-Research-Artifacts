from src.cli import CommandLineInterface
from src.database import Database

def main() -> None:
    """Application entry point."""
    cli = CommandLineInterface()
    cli.run()

if __name__ == "__main__":
    main()
