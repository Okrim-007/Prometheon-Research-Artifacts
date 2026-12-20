from src.models import Note

def display_main_menu():
    print("\n" + "="*50)
    print("PROMETHEON NOTES")
    print("="*50)
    print("1. View all notes")
    print("2. Create new note")
    print("3. View note details")
    print("4. Edit note")
    print("5. Delete note")
    print("6. Exit")
    print("="*50)

def display_notes_list(notes):
    if not notes:
        print("\nNo notes found.")
        return
    print("\n" + "-"*50)
    print("NOTES LIST")
    print("-"*50)
    for i, note in enumerate(notes, 1):
        print(f"{i}. [{note.id}] {note.title}")
        print(f"   Updated: {note.updated_at}")
    print("-"*50)

def prompt_note_input(editing=False):
    if editing:
        print("\nEdit Note")
    else:
        print("\nCreate New Note")
    title = input("Title: ").strip()
    if not title:
        print("Title cannot be empty.")
        return None
    print("Content (press Enter twice to finish):")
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
        return None
    return (title, content)

def prompt_selection(prompt_text, max_value):
    while True:
        try:
            choice = input(prompt_text).strip()
            choice_int = int(choice)
            if 1 <= choice_int <= max_value:
                return choice_int
            print(f"Please enter a number between 1 and {max_value}.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def display_note(note):
    print("\n" + "="*50)
    print(f"ID: {note.id}")
    print(f"Title: {note.title}")
    print(f"Created: {note.created_at}")
    print(f"Updated: {note.updated_at}")
    print("-"*50)
    print(note.content)
    print("="*50)

def confirm_action(action_text):
    response = input(f"\n{action_text} (y/n): ").strip().lower()
    return response == 'y'

def display_message(message):
    print(f"\n{message}")
