import sys
from src.database import initialize_database
from src.note_service import create_note, list_notes, view_note, save_note

def display_menu() -> None:
    """Display the main menu options."""
    print("\n=== Notes Application ===")
    print("1. Create new note")
    print("2. List all notes")
    print("3. View note")
    print("4. Edit note")
    print("5. Exit")
    print("=========================")

def handle_create_note() -> None:
    """Handle the create note flow."""
    print("\n--- Create New Note ---")
    title = input("Enter note title: ").strip()
    if not title:
        print("Error: Title cannot be empty.")
        return
    
    print("Enter note content (press Enter twice to finish):")
    lines = []
    while True:
        line = input()
        if line == "" and (not lines or lines[-1] == ""):
            if lines and lines[-1] == "":
                lines.pop()
            break
        lines.append(line)
    
    content = "\n".join(lines).strip()
    if not content:
        print("Error: Content cannot be empty.")
        return
    
    try:
        note_id = create_note(title, content)
        print(f"Note created successfully with ID: {note_id}")
    except Exception as e:
        print(f"Error creating note: {e}")

def handle_list_notes() -> None:
    """Handle the list notes flow."""
    print("\n--- All Notes ---")
    try:
        notes = list_notes()
        if not notes:
            print("No notes found.")
            return
        
        for note in notes:
            print(f"\nID: {note['id']}")
            print(f"Title: {note['title']}")
            print(f"Created: {note['created_at']}")
            print(f"Updated: {note['updated_at']}")
            preview = note['content'][:50]
            if len(note['content']) > 50:
                preview += "..."
            print(f"Preview: {preview}")
            print("-" * 40)
    except Exception as e:
        print(f"Error listing notes: {e}")

def handle_view_note() -> None:
    """Handle the view note flow."""
    print("\n--- View Note ---")
    try:
        note_id = int(input("Enter note ID: ").strip())
    except ValueError:
        print("Error: Invalid note ID.")
        return
    
    try:
        note = view_note(note_id)
        if not note:
            print(f"Note with ID {note_id} not found.")
            return
        
        print(f"\nID: {note['id']}")
        print(f"Title: {note['title']}")
        print(f"Created: {note['created_at']}")
        print(f"Updated: {note['updated_at']}")
        print(f"\nContent:\n{note['content']}")
    except Exception as e:
        print(f"Error viewing note: {e}")

def handle_edit_note() -> None:
    """Handle the edit note flow."""
    print("\n--- Edit Note ---")
    try:
        note_id = int(input("Enter note ID: ").strip())
    except ValueError:
        print("Error: Invalid note ID.")
        return
    
    try:
        note = view_note(note_id)
        if not note:
            print(f"Note with ID {note_id} not found.")
            return
        
        print(f"\nCurrent title: {note['title']}")
        new_title = input("Enter new title (or press Enter to keep current): ").strip()
        if not new_title:
            new_title = note['title']
        
        print(f"\nCurrent content:\n{note['content']}")
        print("\nEnter new content (press Enter twice to finish):")
        lines = []
        while True:
            line = input()
            if line == "" and (not lines or lines[-1] == ""):
                if lines and lines[-1] == "":
                    lines.pop()
                break
            lines.append(line)
        
        new_content = "\n".join(lines).strip()
        if not new_content:
            new_content = note['content']
        
        if save_note(note_id, new_title, new_content):
            print("Note updated successfully.")
        else:
            print("Error: Failed to update note.")
    except Exception as e:
        print(f"Error editing note: {e}")

def handle_user_choice(choice: str) -> bool:
    """Handle user menu choice. Returns False if user wants to exit."""
    if choice == '1':
        handle_create_note()
    elif choice == '2':
        handle_list_notes()
    elif choice == '3':
        handle_view_note()
    elif choice == '4':
        handle_edit_note()
    elif choice == '5':
        print("\nGoodbye!")
        return False
    else:
        print("\nInvalid choice. Please try again.")
    
    return True

def main() -> None:
    """Main application entry point."""
    try:
        initialize_database()
    except Exception as e:
        print(f"Error initializing database: {e}")
        sys.exit(1)
    
    print("Welcome to Notes Application!")
    
    while True:
        display_menu()
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if not handle_user_choice(choice):
            break

if __name__ == '__main__':
    main()
