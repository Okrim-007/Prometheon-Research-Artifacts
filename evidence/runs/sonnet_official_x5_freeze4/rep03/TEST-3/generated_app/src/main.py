from src.flows import (
    flow_create_note,
    flow_list_notes,
    flow_view_note,
    flow_initialize_application
)
from src.cli import display_menu

def main():
    """Main application entry point."""
    flow_initialize_application()
    
    while True:
        choice = display_menu()
        
        if choice == "1":
            flow_create_note()
        elif choice == "2":
            flow_list_notes()
        elif choice == "3":
            flow_view_note()
        elif choice == "4":
            print("\nGoodbye!")
            break
        else:
            print("\nInvalid choice. Please enter 1-4.")

if __name__ == "__main__":
    main()
