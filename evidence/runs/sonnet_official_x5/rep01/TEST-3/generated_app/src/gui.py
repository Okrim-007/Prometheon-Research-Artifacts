import tkinter as tk
from tkinter import messagebox, scrolledtext
from typing import Optional
from src.database import DatabaseManager
from src.models import Note


class NotesApplication:
    """Main GUI application for notes management."""

    def __init__(self, db_manager: DatabaseManager):
        """Initialize the notes application with database manager."""
        self.db_manager = db_manager
        self.current_note: Optional[Note] = None
        
        # Create main window
        self.root = tk.Tk()
        self.root.title("Notes Application")
        self.root.geometry("800x600")
        
        # Create UI components
        self._create_widgets()
        self._load_notes()

    def _create_widgets(self) -> None:
        """Create and layout all GUI widgets."""
        # Main container with two panes
        main_frame = tk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Left pane - Notes list
        left_frame = tk.Frame(main_frame, width=250)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, padx=(0, 10))
        
        tk.Label(left_frame, text="Notes", font=("Arial", 12, "bold")).pack()
        
        # Listbox with scrollbar
        list_frame = tk.Frame(left_frame)
        list_frame.pack(fill=tk.BOTH, expand=True, pady=5)
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.notes_listbox = tk.Listbox(list_frame, yscrollcommand=scrollbar.set)
        self.notes_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.notes_listbox.yview)
        self.notes_listbox.bind("<<ListboxSelect>>", self._on_note_select)
        
        # List action buttons
        list_btn_frame = tk.Frame(left_frame)
        list_btn_frame.pack(fill=tk.X, pady=5)
        
        tk.Button(list_btn_frame, text="New Note", command=self._new_note).pack(side=tk.LEFT, padx=2)
        tk.Button(list_btn_frame, text="Delete", command=self._delete_note).pack(side=tk.LEFT, padx=2)
        
        # Right pane - Note detail
        right_frame = tk.Frame(main_frame)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        tk.Label(right_frame, text="Title:", font=("Arial", 10)).pack(anchor=tk.W)
        
        self.title_entry = tk.Entry(right_frame, font=("Arial", 12))
        self.title_entry.pack(fill=tk.X, pady=(0, 10))
        
        tk.Label(right_frame, text="Content:", font=("Arial", 10)).pack(anchor=tk.W)
        
        self.content_text = scrolledtext.ScrolledText(right_frame, font=("Arial", 10), wrap=tk.WORD)
        self.content_text.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Detail action buttons
        detail_btn_frame = tk.Frame(right_frame)
        detail_btn_frame.pack(fill=tk.X)
        
        tk.Button(detail_btn_frame, text="Save", command=self._save_note, bg="#4CAF50", fg="white").pack(side=tk.LEFT, padx=2)
        tk.Button(detail_btn_frame, text="Clear", command=self._clear_form).pack(side=tk.LEFT, padx=2)

    def _load_notes(self) -> None:
        """Load all notes from database into listbox."""
        self.notes_listbox.delete(0, tk.END)
        notes = self.db_manager.get_all_notes()
        
        for note in notes:
            display_text = f"{note.title[:30]}.." if len(note.title) > 30 else note.title
            self.notes_listbox.insert(tk.END, display_text)
            self.notes_listbox.itemconfig(tk.END, selectbackground="#2196F3")
        
        # Store notes for reference
        self.notes_list = notes

    def _on_note_select(self, event) -> None:
        """Handle note selection from listbox."""
        selection = self.notes_listbox.curselection()
        if not selection:
            return
        
        index = selection[0]
        if index < len(self.notes_list):
            self.current_note = self.notes_list[index]
            self._display_note(self.current_note)

    def _display_note(self, note: Note) -> None:
        """Display note details in the form."""
        self.title_entry.delete(0, tk.END)
        self.title_entry.insert(0, note.title)
        
        self.content_text.delete("1.0", tk.END)
        self.content_text.insert("1.0", note.content)

    def _new_note(self) -> None:
        """Create a new empty note."""
        self.current_note = None
        self._clear_form()
        self.title_entry.focus()

    def _save_note(self) -> None:
        """Save current note to database."""
        title = self.title_entry.get().strip()
        content = self.content_text.get("1.0", tk.END).strip()
        
        if not title:
            messagebox.showwarning("Validation Error", "Title cannot be empty")
            return
        
        if self.current_note and self.current_note.id:
            # Update existing note
            success = self.db_manager.update_note(self.current_note.id, title, content)
            if success:
                messagebox.showinfo("Success", "Note updated successfully")
            else:
                messagebox.showerror("Error", "Failed to update note")
        else:
            # Create new note
            note_id = self.db_manager.create_note(title, content)
            if note_id:
                messagebox.showinfo("Success", "Note created successfully")
            else:
                messagebox.showerror("Error", "Failed to create note")
        
        self._load_notes()
        self._clear_form()

    def _delete_note(self) -> None:
        """Delete selected note from database."""
        selection = self.notes_listbox.curselection()
        if not selection:
            messagebox.showwarning("No Selection", "Please select a note to delete")
            return
        
        index = selection[0]
        if index >= len(self.notes_list):
            return
        
        note = self.notes_list[index]
        
        if messagebox.askyesno("Confirm Delete", f"Delete note '{note.title}'?"):
            success = self.db_manager.delete_note(note.id)
            if success:
                messagebox.showinfo("Success", "Note deleted successfully")
                self._load_notes()
                self._clear_form()
            else:
                messagebox.showerror("Error", "Failed to delete note")

    def _clear_form(self) -> None:
        """Clear the note detail form."""
        self.title_entry.delete(0, tk.END)
        self.content_text.delete("1.0", tk.END)
        self.current_note = None

    def run(self) -> None:
        """Start the GUI event loop."""
        self.root.mainloop()
