from src.database import initialize_database
from src.note_service import create_note, list_notes, get_note_by_id


def display_menu():
    print("\n=== Notes Application ===")
    print("1. Create a new note")
    print("2. List all notes")
    print("3. View a note by ID")
    print("4. Exit")
    return input("Select an option: ").strip()


def handle_create_note():
    print("\n--- Create New Note ---")
    title = input("Enter note title: ").strip()
    if not title:
        print("Title cannot be empty.")
        return
    content = input("Enter note content: ").strip()
    if not content:
        print("Content cannot be empty.")
        return
    note_id = create_note(title, content)
    print(f"Note created successfully with ID: {note_id}")


def handle_list_notes():
    print("\n--- All Notes ---")
    notes = list_notes()
    if not notes:
        print("No notes found.")
        return
    for note in notes:
        print(f"ID: {note.id} | Title: {note.title} | Created: {note.created_at}")


def handle_view_note():
    print("\n--- View Note ---")
    try:
        note_id = int(input("Enter note ID: ").strip())
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return
    note = get_note_by_id(note_id)
    if note:
        print(f"\nID: {note.id}")
        print(f"Title: {note.title}")
        print(f"Content: {note.content}")
        print(f"Created: {note.created_at}")
        print(f"Updated: {note.updated_at}")
    else:
        print(f"No note found with ID: {note_id}")


def main():
    initialize_database()
    print("Notes application initialized.")
    
    while True:
        choice = display_menu()
        
        if choice == "1":
            handle_create_note()
        elif choice == "2":
            handle_list_notes()
        elif choice == "3":
            handle_view_note()
        elif choice == "4":
            print("Exiting application. Goodbye!")
            break
        else:
            print("Invalid option. Please select 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
