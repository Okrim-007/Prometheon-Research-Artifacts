def display_menu():
    print("\n=== Notes Application ===")
    print("1. Create Note")
    print("2. View All Notes")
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
        print("Content cannot be empty.")
        return prompt_content()
    return content

def prompt_note_selection(notes):
    if not notes:
        print("No notes available.")
        return None
    
    for i, note in enumerate(notes, 1):
        print(f"{i}. {note.title} (Updated: {note.updated_at})")
    
    while True:
        try:
            choice = int(input("\nSelect a note (number): ").strip())
            if 1 <= choice <= len(notes):
                return notes[choice - 1]
            print(f"Please enter a number between 1 and {len(notes)}.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def prompt_confirmation(message):
    while True:
        response = input(f"{message} (y/n): ").strip().lower()
        if response in ('y', 'yes'):
            return True
        elif response in ('n', 'no'):
            return False
        print("Please enter 'y' or 'n'.")

def display_notes(notes):
    if not notes:
        print("\nNo notes found.")
        return
    
    print("\n=== All Notes ===")
    for i, note in enumerate(notes, 1):
        print(f"{i}. {note.title}")
        print(f"   Created: {note.created_at}")
        print(f"   Updated: {note.updated_at}")
        print()

def display_note(note):
    print("\n=== Note ===")
    print(f"Title: {note.title}")
    print(f"Content:\n{note.content}")
    print(f"\nCreated: {note.created_at}")
    print(f"Updated: {note.updated_at}")
    print()

def display_message(message):
    print(f"\n{message}")
