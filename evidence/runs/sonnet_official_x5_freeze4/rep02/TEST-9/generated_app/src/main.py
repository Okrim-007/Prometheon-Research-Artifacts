import sys
from src.commands import IndexCommand, QueryCommand, ManageCommand
from src.config import Config
from src.database import Database

def main():
    db = Database()
    db.initialize()
    
    if len(sys.argv) < 2:
        print("Usage: python -m src.main <command> [args]")
        print("Commands:")
        print("  index <directory>     - Index documents in directory")
        print("  query <question>      - Search for answer to question")
        print("  manage <action>       - Manage index (list|remove|rebuild|stats)")
        sys.exit(1)
    
    command = sys.argv[1].lower()
    
    if command == "index":
        if len(sys.argv) < 3:
            print("Error: index command requires directory path")
            sys.exit(1)
        cmd = IndexCommand()
        cmd.execute(sys.argv[2])
    elif command == "query":
        if len(sys.argv) < 3:
            print("Error: query command requires question")
            sys.exit(1)
        question = ' '.join(sys.argv[2:])
        cmd = QueryCommand()
        cmd.execute(question)
    elif command == "manage":
        if len(sys.argv) < 3:
            print("Error: manage command requires action (list|remove|rebuild|stats)")
            sys.exit(1)
        action = sys.argv[2].lower()
        cmd = ManageCommand()
        if action == "list":
            cmd.list_documents()
        elif action == "remove":
            if len(sys.argv) < 4:
                print("Error: remove requires document ID")
                sys.exit(1)
            cmd.remove_document(int(sys.argv[3]))
        elif action == "rebuild":
            cmd.rebuild_index()
        elif action == "stats":
            cmd.show_stats()
        else:
            print(f"Unknown manage action: {action}")
            sys.exit(1)
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)

if __name__ == "__main__":
    main()
