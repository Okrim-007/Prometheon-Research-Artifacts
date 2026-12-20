import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from typing import Optional
from src.database import DatabaseManager
from src.models import Note


class NotesApplication:
    """Tkinter-based GUI for notes application."""
    
    def __init__(self, db_manager: DatabaseManager):
        self.db_manager = db_manager
        self.current_note_id: Optional[int] = None
        
        # Create main window
        self.root = tk.Tk()
        self.root.title("Notes Application")
        self.root.geometry("800x600")
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.columnconfigure(1, weight=2)
        self.root.rowconfigure(0, weight=1)
        
        self._create_widgets()
        self._load_notes()
    
    def _create_widgets(self) -> None:
        """Create and layout GUI widgets."""
        # Left panel - Notes list
        left_frame = ttk.Frame(self.root, padding="10")
        left_frame.grid(row=0, column=0, sticky="nsew")
        left_frame.rowconfigure(1, weight=1)
        left_frame.columnconfigure(0, weight=1)
        
        ttk.Label(left_frame, text="Notes", font=('Arial', 14, 'bold')).grid(row=0, column=0, sticky="w", pady=(0, 10))
        
        # Notes listbox with scrollbar
        list_frame = ttk.Frame(left_frame)
        list_frame.grid(row=1, column=0, sticky="nsew")
        list_frame.rowconfigure(0, weight=1)
        list_frame.columnconfigure(0, weight=1)
        
        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.grid(row=0, column=1, sticky="ns")
        
        self.notes_listbox = tk.Listbox(list_frame, yscrollcommand=scrollbar.set)
        self.notes_listbox.grid(row=0, column=0, sticky="nsew")
        scrollbar.config(command=self.notes_listbox.yview)
        self.notes_listbox.bind('<<ListboxSelect>>', self._on_note_select)
        
        # Buttons
        button_frame = ttk.Frame(left_frame)
        button_frame.grid(row=2, column=0, sticky="ew", pady=(10, 0))
        
        ttk.Button(button_frame, text="New Note", command=self._new_note).pack(side="left", padx=(0, 5))
        ttk.Button(button_frame, text="Delete", command=self._delete_note).pack(side="left")
        
        # Right panel - Note editor
        right_frame = ttk.Frame(self.root, padding="10")
        right_frame.grid(row=0, column=1, sticky="nsew")
        right_frame.rowconfigure(2, weight=1)
        right_frame.columnconfigure(0, weight=1)
        
        ttk.Label(right_frame, text="Title:").grid(row=0, column=0, sticky="w", pady=(0, 5))
        
        self.title_entry = ttk.Entry(right_frame, font=('Arial', 12))
        self.title_entry.grid(row=1, column=0, sticky="ew", pady=(0, 10))
        
        ttk.Label(right_frame, text="Content:").grid(row=2, column=0, sticky="nw", pady=(0, 5))
        
        self.content_text = scrolledtext.ScrolledText(right_frame, wrap=tk.WORD, font=('Arial', 10))
        self.content_text.grid(row=3, column=0, sticky="nsew", pady=(0, 10))
        
        # Save button
        ttk.Button(right_frame, text="Save", command=self._save_note).grid(row=4, column=0, sticky="e")
        
        # Initially disable editor
        self._set_editor_state(False)
    
    def _set_editor_state(self, enabled: bool) -> None:
        """Enable or disable editor widgets."""
        state = 'normal' if enabled else 'disabled'
        self.title_entry.config(state=state)
        self.content_text.config(state=state)
    
    def _load_notes(self) -> None:
        """Load all notes into the listbox."""
        self.notes_listbox.delete(0, tk.END)
        notes = self.db_manager.get_all_notes()
        
        for row in notes:
            note = Note.from_row(row)
            display_text = f"{note.title[:50]}.." if len(note.title) > 50 else note.title
            self.notes_listbox.insert(tk.END, display_text)
            self.notes_listbox.itemconfig(tk.END, {'note_id': note.id})
    
    def _on_note_select(self, event) -> None:
        """Handle note selection from listbox."""
        selection = self.notes_listbox.curselection()
        if not selection:
            return
        
        index = selection[0]
        notes = self.db_manager.get_all_notes()
        if index >= len(notes):
            return
        
        note = Note.from_row(notes[index])
        self.current_note_id = note.id
        
        self._set_editor_state(True)
        self.title_entry.delete(0, tk.END)
        self.title_entry.insert(0, note.title)
        
        self.content_text.config(state='normal')
        self.content_text.delete('1.0', tk.END)
        self.content_text.insert('1.0', note.content)
    
    def _new_note(self) -> None:
        """Create a new note."""
        self.current_note_id = None
        self.notes_listbox.selection_clear(0, tk.END)
        
        self._set_editor_state(True)
        self.title_entry.delete(0, tk.END)
        self.content_text.config(state='normal')
        self.content_text.delete('1.0', tk.END)
        self.title_entry.focus()
    
    def _save_note(self) -> None:
        """Save the current note."""
        title = self.title_entry.get().strip()
        content = self.content_text.get('1.0', tk.END).strip()
        
        if not title or not content:
            messagebox.showwarning("Validation Error", "Title and content cannot be empty.")
            return
        
        note = Note(title=title, content=content)
        if not note.validate():
            messagebox.showwarning("Validation Error", "Invalid note data.")
            return
        
        try:
            if self.current_note_id:
                # Update existing note
                self.db_manager.update_note(self.current_note_id, title, content)
                messagebox.showinfo("Success", "Note updated successfully.")
            else:
                # Create new note
                note_id = self.db_manager.create_note(title, content)
                self.current_note_id = note_id
                messagebox.showinfo("Success", "Note created successfully.")
            
            self._load_notes()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save note: {str(e)}")
    
    def _delete_note(self) -> None:
        """Delete the selected note."""
        if not self.current_note_id:
            messagebox.showwarning("No Selection", "Please select a note to delete.")
            return
        
        result = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this note?"
        )
        
        if result:
            try:
                self.db_manager.delete_note(self.current_note_id)
                self.current_note_id = None
                
                self.title_entry.delete(0, tk.END)
                self.content_text.delete('1.0', tk.END)
                self._set_editor_state(False)
                
                self._load_notes()
                messagebox.showinfo("Success", "Note deleted successfully.")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to delete note: {str(e)}")
    
    def run(self) -> None:
        """Start the GUI event loop."""
        self.root.mainloop()
