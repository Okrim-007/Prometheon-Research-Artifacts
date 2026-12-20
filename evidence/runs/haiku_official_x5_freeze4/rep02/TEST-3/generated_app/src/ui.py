def display_menu():
    print("\n=== Notes Application ===")
    print("1. Create Note")
    print("2. View All Notes")
    print("3. View Note")
    print("4. Update Note")
    print("5. Delete Note")
    print("6. Exit")
    print("========================")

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
    return content if content else "(empty)"

def prompt_selection(prompt_text):
    while True:
        try:
            value = input(prompt_text).strip()
            return int(value)
        except ValueError:
            print("Invalid input. Please enter a number.")

def confirm_action(action_text):
    response = input(f"{action_text} (y/n): ").strip().lower()
    return response == 'y'

def display_notes(notes):
    if not notes:
        print("No notes found.")
        return
    print("\n=== All Notes ===")
    for note in notes:
        print(f"[{note.id}] {note.title}")
        print(f"    Updated: {note.updated_at}")
    print("==================")

def display_note(note):
    print("\n=== Note ===")
    print(f"ID: {note.id}")
    print(f"Title: {note.title}")
    print(f"Content:\n{note.content}")
    print(f"Created: {note.created_at}")
    print(f"Updated: {note.updated_at}")
    print("==============")

def display_message(message):
    print(f"\n{message}")
