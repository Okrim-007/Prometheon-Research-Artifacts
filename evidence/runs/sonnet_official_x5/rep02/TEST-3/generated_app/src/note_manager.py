from typing import List, Optional, Tuple
import src.database as database

class NoteManager:
    """Business logic layer for note operations."""
    
    def __init__(self):
        """Initialize the note manager."""
        database.init_database()
    
    def create_note(self, title: str, content: str) -> Tuple[bool, str, Optional[int]]:
        """Create a new note with validation.
        
        Returns:
            Tuple of (success: bool, message: str, note_id: Optional[int])
        """
        if not title or not title.strip():
            return (False, "Title cannot be empty", None)
        if not content or not content.strip():
            return (False, "Content cannot be empty", None)
        
        try:
            note_id = database.create_note(title.strip(), content.strip())
            return (True, "Note created successfully", note_id)
        except Exception as e:
            return (False, f"Error creating note: {str(e)}", None)
    
    def get_all_notes(self) -> List[Tuple[int, str, str, str, str]]:
        """Get all notes.
        
        Returns:
            List of tuples (id, title, content, created_at, updated_at)
        """
        try:
            return database.get_all_notes()
        except Exception:
            return []
    
    def get_note(self, note_id: int) -> Optional[Tuple[int, str, str, str, str]]:
        """Get a single note by ID.
        
        Returns:
            Tuple (id, title, content, created_at, updated_at) or None
        """
        try:
            return database.get_note_by_id(note_id)
        except Exception:
            return None
    
    def update_note(self, note_id: int, title: str, content: str) -> Tuple[bool, str]:
        """Update an existing note with validation.
        
        Returns:
            Tuple of (success: bool, message: str)
        """
        if not title or not title.strip():
            return (False, "Title cannot be empty")
        if not content or not content.strip():
            return (False, "Content cannot be empty")
        
        try:
            success = database.update_note(note_id, title.strip(), content.strip())
            if success:
                return (True, "Note updated successfully")
            else:
                return (False, "Note not found")
        except Exception as e:
            return (False, f"Error updating note: {str(e)}")
    
    def delete_note(self, note_id: int) -> Tuple[bool, str]:
        """Delete a note by ID.
        
        Returns:
            Tuple of (success: bool, message: str)
        """
        try:
            success = database.delete_note(note_id)
            if success:
                return (True, "Note deleted successfully")
            else:
                return (False, "Note not found")
        except Exception as e:
            return (False, f"Error deleting note: {str(e)}")
