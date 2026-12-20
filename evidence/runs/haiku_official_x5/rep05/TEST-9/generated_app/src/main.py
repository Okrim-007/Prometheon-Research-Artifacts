from src.cli import CLIHandler

def main() -> None:
    """Application entry point."""
    cli = CLIHandler()
    cli.run()

if __name__ == "__main__":
    main()
