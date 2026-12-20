def display_menu():
    print("\n=== Notes Application ===")
    print("1. Create Note")
    print("2. List All Notes")
    print("3. View Note")
    print("4. Update Note")
    print("5. Delete Note")
    print("6. Exit")
    choice = input("\nSelect an option (1-6): ").strip()
    return choice

def prompt_title():
    while True:
        title = input("Enter note title: ").strip()
        if title:
            return title
        print("Title cannot be empty.")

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
    content = "\n".join(lines).strip()
    if not content:
        return "(empty)"
    return content

def prompt_note_selection(total_notes):
    while True:
        try:
            choice = int(input(f"\nSelect note (1-{total_notes}): ").strip())
            if 1 <= choice <= total_notes:
                return choice
            print(f"Please enter a number between 1 and {total_notes}.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def prompt_confirmation(message):
    response = input(f"\n{message} (y/n): ").strip().lower()
    return response == 'y'

def display_notes(notes):
    print("\n=== Notes ===")
    for i, note in enumerate(notes, 1):
        print(f"{i}. {note.title} (Updated: {note.updated_at})")

def display_note(note):
    print("\n=== Note Details ===")
    print(f"Title: {note.title}")
    print(f"Content:\n{note.content}")
    print(f"Created: {note.created_at}")
    print(f"Updated: {note.updated_at}")

def display_message(message):
    print(f"\n{message}")
