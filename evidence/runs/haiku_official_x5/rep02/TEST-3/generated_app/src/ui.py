def display_menu():
    print("\n=== Notes Application ===")
    print("1. Create a new note")
    print("2. List all notes")
    print("3. View a note")
    print("4. Update a note")
    print("5. Delete a note")
    print("6. Exit")
    return input("\nSelect an option (1-6): ").strip()

def prompt_title():
    return input("Enter note title: ").strip()

def prompt_content():
    print("Enter note content (press Enter twice to finish):")
    lines = []
    empty_count = 0
    while True:
        line = input()
        if line == "":
            empty_count += 1
            if empty_count >= 2:
                break
            lines.append(line)
        else:
            empty_count = 0
            lines.append(line)
    return "\n".join(lines).strip()

def prompt_note_id():
    return input("Enter note ID: ").strip()

def prompt_confirmation(message):
    response = input(f"{message} (y/n): ").strip().lower()
    return response == 'y'

def display_notes(notes):
    print("\n=== Notes ===")
    for note in notes:
        print(f"ID: {note['id']}, Title: {note['title']}, Updated: {note['updated_at']}")

def display_note(note):
    print("\n=== Note ===")
    print(f"ID: {note['id']}")
    print(f"Title: {note['title']}")
    print(f"Content:\n{note['content']}")
    print(f"Created: {note['created_at']}")
    print(f"Updated: {note['updated_at']}")

def display_message(message):
    print(f"\n{message}")
