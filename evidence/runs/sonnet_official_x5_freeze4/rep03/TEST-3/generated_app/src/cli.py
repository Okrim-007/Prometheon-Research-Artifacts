def display_menu():
    """Display the main menu and return the user's choice."""
    print("\n=== Note Taking Application ===")
    print("1. Create a new note")
    print("2. List all notes")
    print("3. View a note")
    print("4. Exit")
    choice = input("\nEnter your choice (1-4): ").strip()
    return choice

def prompt_for_title():
    """Prompt the user to enter a note title."""
    title = input("\nEnter note title: ").strip()
    return title

def prompt_for_content():
    """Prompt the user to enter note content."""
    print("Enter note content (press Enter twice to finish):")
    lines = []
    while True:
        line = input()
        if line == "":
            if lines and lines[-1] == "":
                lines.pop()
                break
        lines.append(line)
    return "\n".join(lines)

def prompt_for_note_id():
    """Prompt the user to enter a note ID."""
    note_id = input("\nEnter note ID: ").strip()
    return note_id

def display_notes_list(notes):
    """Display a list of notes."""
    if not notes:
        print("\nNo notes found.")
        return
    print("\n=== All Notes ===")
    for note_id, title, created_at in notes:
        print(f"ID: {note_id} | Title: {title} | Created: {created_at}")

def display_note_details(note):
    """Display the full details of a note."""
    if not note:
        print("\nNote not found.")
        return
    note_id, title, content, created_at = note
    print("\n=== Note Details ===")
    print(f"ID: {note_id}")
    print(f"Title: {title}")
    print(f"Created: {created_at}")
    print(f"\nContent:\n{content}")

def confirm_creation(note_id):
    """Display confirmation message after note creation."""
    print(f"\nNote created successfully with ID: {note_id}")
