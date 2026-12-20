from src.flows import (
    flow_initialize_application,
    flow_create_note,
    flow_list_notes,
    flow_view_note
)
from src.ui import display_menu

def main() -> None:
    """Main application entry point."""
    flow_initialize_application()
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-4): ").strip()
        
        if choice == "1":
            flow_create_note()
        elif choice == "2":
            flow_list_notes()
        elif choice == "3":
            flow_view_note()
        elif choice == "4":
            print("\nExiting application. Goodbye!")
            break
        else:
            print("\nInvalid choice. Please enter a number between 1 and 4.")

if __name__ == "__main__":
    main()
