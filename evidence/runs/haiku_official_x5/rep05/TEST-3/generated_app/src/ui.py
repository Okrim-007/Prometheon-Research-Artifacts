def display_menu():
    print("\n=== Notes Application ===")
    print("1. Create a new note")
    print("2. List all notes")
    print("3. View a note")
    print("4. Update a note")
    print("5. Delete a note")
    print("6. Exit")
    choice = input("\nEnter your choice (1-6): ").strip()
    return choice

def prompt_title():
    title = input("Enter note title: ").strip()
    while not title:
        print("Title cannot be empty.")
        title = input("Enter note title: ").strip()
    return title

def prompt_content():
    content = input("Enter note content: ").strip()
    while not content:
        print("Content cannot be empty.")
        content = input("Enter note content: ").strip()
    return content

def prompt_note_id():
    while True:
        try:
            note_id = int(input("Enter note ID: ").strip())
            return note_id
        except ValueError:
            print("Please enter a valid integer ID.")

def prompt_confirmation(message):
    response = input(f"{message} (y/n): ").strip().lower()
    return response == 'y'

def display_notes(notes):
    print("\n=== Notes ===")
    for note in notes:
        print(f"ID: {note['id']} | Title: {note['title']} | Updated: {note['updated_at']}")

def display_note(note):
    print("\n=== Note ===")
    print(f"ID: {note['id']}")
    print(f"Title: {note['title']}")
    print(f"Content: {note['content']}")
    print(f"Created: {note['created_at']}")
    print(f"Updated: {note['updated_at']}")

def display_message(message):
    print(f"\n{message}")
