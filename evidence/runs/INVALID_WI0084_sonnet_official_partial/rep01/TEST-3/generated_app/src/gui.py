import tkinter as tk
from tkinter import messagebox, scrolledtext
from typing import Optional
from src.database import DatabaseManager
from src.models import Note


class NotesApplication:
    """Tkinter-based GUI for notes application."""
    
    def __init__(self, db_manager: DatabaseManager):
        self.db_manager = db_manager
        self.current_note: Optional[Note] = None
        
        self.root = tk.Tk()
        self.root.title("Notes Application")
        self.root.geometry("800x600")
        
        self._create_widgets()
        self._load_notes()
    
    def _create_widgets(self):
        """Create and layout GUI widgets."""
        # Left panel - Notes list
        left_frame = tk.Frame(self.root, width=250, bg='#f0f0f0')
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=False)
        
        tk.Label(left_frame, text="Notes", font=('Arial', 14, 'bold'), bg='#f0f0f0').pack(pady=10)
        
        self.notes_listbox = tk.Listbox(left_frame, font=('Arial', 10))
        self.notes_listbox.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        self.notes_listbox.bind('<<ListboxSelect>>', self._on_note_select)
        
        btn_frame = tk.Frame(left_frame, bg='#f0f0f0')
        btn_frame.pack(fill=tk.X, padx=5, pady=5)
        
        tk.Button(btn_frame, text="New Note", command=self._new_note).pack(fill=tk.X, pady=2)
        tk.Button(btn_frame, text="Delete Note", command=self._delete_note).pack(fill=tk.X, pady=2)
        
        # Right panel - Note details
        right_frame = tk.Frame(self.root)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        tk.Label(right_frame, text="Title:", font=('Arial', 10)).pack(anchor=tk.W, padx=10, pady=(10, 0))
        self.title_entry = tk.Entry(right_frame, font=('Arial', 12))
        self.title_entry.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Label(right_frame, text="Content:", font=('Arial', 10)).pack(anchor=tk.W, padx=10, pady=(10, 0))
        self.content_text = scrolledtext.ScrolledText(right_frame, font=('Arial', 11), wrap=tk.WORD)
        self.content_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        action_frame = tk.Frame(right_frame)
        action_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Button(action_frame, text="Save", command=self._save_note, bg='#4CAF50', fg='white', font=('Arial', 10, 'bold')).pack(side=tk.LEFT, padx=5)
        tk.Button(action_frame, text="Clear", command=self._clear_fields).pack(side=tk.LEFT, padx=5)
    
    def _load_notes(self):
        """Load all notes into the listbox."""
        self.notes_listbox.delete(0, tk.END)
        notes = self.db_manager.get_all_notes()
        
        for note in notes:
            display_text = f"{note.title[:30]}.." if len(note.title) > 30 else note.title
            self.notes_listbox.insert(tk.END, display_text)
            self.notes_listbox.itemconfig(tk.END, {'fg': 'black'})
        
        self.notes_data = notes
    
    def _on_note_select(self, event):
        """Handle note selection from listbox."""
        selection = self.notes_listbox.curselection()
        if not selection:
            return
        
        index = selection[0]
        if index < len(self.notes_data):
            self.current_note = self.notes_data[index]
            self._display_note(self.current_note)
    
    def _display_note(self, note: Note):
        """Display note details in the editor."""
        self.title_entry.delete(0, tk.END)
        self.title_entry.insert(0, note.title)
        
        self.content_text.delete('1.0', tk.END)
        self.content_text.insert('1.0', note.content)
    
    def _new_note(self):
        """Create a new note."""
        self.current_note = None
        self._clear_fields()
        self.title_entry.focus()
    
    def _save_note(self):
        """Save the current note (create or update)."""
        title = self.title_entry.get().strip()
        content = self.content_text.get('1.0', tk.END).strip()
        
        if not title or not content:
            messagebox.showwarning("Validation Error", "Title and content cannot be empty.")
            return
        
        if self.current_note:
            # Update existing note
            self.current_note.title = title
            self.current_note.content = content
            if self.db_manager.update_note(self.current_note):
                messagebox.showinfo("Success", "Note updated successfully.")
                self._load_notes()
            else:
                messagebox.showerror("Error", "Failed to update note.")
        else:
            # Create new note
            note = Note(title=title, content=content)
            if note.validate():
                note_id = self.db_manager.create_note(note)
                note.id = note_id
                self.current_note = note
                messagebox.showinfo("Success", "Note created successfully.")
                self._load_notes()
            else:
                messagebox.showerror("Error", "Failed to create note.")
    
    def _delete_note(self):
        """Delete the selected note."""
        if not self.current_note:
            messagebox.showwarning("No Selection", "Please select a note to delete.")
            return
        
        confirm = messagebox.askyesno("Confirm Delete", f"Delete note '{self.current_note.title}'?")
        if confirm:
            if self.db_manager.delete_note(self.current_note.id):
                messagebox.showinfo("Success", "Note deleted successfully.")
                self.current_note = None
                self._clear_fields()
                self._load_notes()
            else:
                messagebox.showerror("Error", "Failed to delete note.")
    
    def _clear_fields(self):
        """Clear the input fields."""
        self.title_entry.delete(0, tk.END)
        self.content_text.delete('1.0', tk.END)
    
    def run(self):
        """Start the GUI event loop."""
        self.root.mainloop()
