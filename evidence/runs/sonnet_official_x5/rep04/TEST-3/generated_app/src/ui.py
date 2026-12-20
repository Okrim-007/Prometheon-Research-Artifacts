def display_menu():
    print("\n=== Note Taking Application ===")
    print("1. Create a new note")
    print("2. List all notes")
    print("3. View a note")
    print("4. Exit")
    print("===============================")

def prompt_for_title():
    return input("Enter note title: ").strip()

def prompt_for_content():
    print("Enter note content (press Enter twice to finish):")
    lines = []
    empty_count = 0
    while empty_count < 2:
        line = input()
        if line == "":
            empty_count += 1
        else:
            empty_count = 0
            lines.append(line)
    return "\n".join(lines)

def prompt_for_note_id():
    return input("Enter note ID: ").strip()

def display_notes_list(notes):
    if not notes:
        print("\nNo notes found.")
        return
    print("\n=== All Notes ===")
    for note_id, title, created_at in notes:
        print(f"ID: {note_id} | {title} | Created: {created_at}")
    print("=================")

def display_note_details(note):
    if not note:
        print("\nNote not found.")
        return
    note_id, title, content, created_at = note
    print("\n=== Note Details ===")
    print(f"ID: {note_id}")
    print(f"Title: {title}")
    print(f"Created: {created_at}")
    print(f"\nContent:\n{content}")
    print("====================")

def display_confirmation(message):
    print(f"\n{message}")
