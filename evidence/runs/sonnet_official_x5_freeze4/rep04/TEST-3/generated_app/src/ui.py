from typing import Optional, List, Tuple

def display_menu() -> None:
    """Display the main menu options."""
    print("\n=== Note Taking Application ===")
    print("1. Create a new note")
    print("2. List all notes")
    print("3. View a note")
    print("4. Exit")
    print("===============================")

def prompt_for_title() -> str:
    """Prompt the user for a note title."""
    return input("Enter note title: ").strip()

def prompt_for_content() -> str:
    """Prompt the user for note content."""
    print("Enter note content (press Enter twice to finish):")
    lines = []
    while True:
        line = input()
        if line == "" and len(lines) > 0 and lines[-1] == "":
            lines.pop()
            break
        lines.append(line)
    return "\n".join(lines)

def prompt_for_note_id() -> Optional[int]:
    """Prompt the user for a note ID and return it as an integer, or None if invalid."""
    try:
        note_id = int(input("Enter note ID: ").strip())
        return note_id
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return None

def display_notes_list(notes: List[Tuple[int, str, str, str]]) -> None:
    """Display a list of notes with ID, title, and creation date."""
    if not notes:
        print("\nNo notes found.")
        return
    print("\n=== All Notes ===")
    for note_id, title, content, created_at in notes:
        print(f"ID: {note_id} | Title: {title} | Created: {created_at}")
    print("=================")

def display_note_details(note: Tuple[int, str, str, str]) -> None:
    """Display the full details of a single note."""
    note_id, title, content, created_at = note
    print("\n=== Note Details ===")
    print(f"ID: {note_id}")
    print(f"Title: {title}")
    print(f"Created: {created_at}")
    print(f"\nContent:\n{content}")
    print("====================")

def display_confirmation(message: str) -> None:
    """Display a confirmation message."""
    print(f"\n{message}")
