import tkinter as tk
from tkinter import messagebox
from tkinter import scrolledtext
from typing import Optional
import src.note_manager as note_manager

class NotesApplication:
    """Main GUI application for notes management."""
    
    def __init__(self, root: tk.Tk):
        """Initialize the GUI application."""
        self.root = root
        self.root.title("Notes Application")
        self.root.geometry("800x600")
        
        self.manager = note_manager.NoteManager()
        self.current_note_id: Optional[int] = None
        
        self._create_widgets()
        self._refresh_note_list()
    
    def _create_widgets(self):
        """Create all GUI widgets."""
        # Left panel - Note list
        left_frame = tk.Frame(self.root, width=250)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, padx=5, pady=5)
        
        tk.Label(left_frame, text="Notes", font=("Arial", 14, "bold")).pack(pady=5)
        
        # Listbox with scrollbar
        list_frame = tk.Frame(left_frame)
        list_frame.pack(fill=tk.BOTH, expand=True)
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.notes_listbox = tk.Listbox(list_frame, yscrollcommand=scrollbar.set)
        self.notes_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.notes_listbox.bind("<<ListboxSelect>>", self._on_note_select)
        
        scrollbar.config(command=self.notes_listbox.yview)
        
        # Buttons
        btn_frame = tk.Frame(left_frame)
        btn_frame.pack(fill=tk.X, pady=5)
        
        tk.Button(btn_frame, text="New Note", command=self._new_note).pack(fill=tk.X, pady=2)
        tk.Button(btn_frame, text="Delete Note", command=self._delete_note).pack(fill=tk.X, pady=2)
        
        # Right panel - Note editor
        right_frame = tk.Frame(self.root)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        tk.Label(right_frame, text="Title:", font=("Arial", 10)).pack(anchor=tk.W)
        self.title_entry = tk.Entry(right_frame, font=("Arial", 12))
        self.title_entry.pack(fill=tk.X, pady=5)
        
        tk.Label(right_frame, text="Content:", font=("Arial", 10)).pack(anchor=tk.W)
        self.content_text = scrolledtext.ScrolledText(right_frame, font=("Arial", 11), wrap=tk.WORD)
        self.content_text.pack(fill=tk.BOTH, expand=True, pady=5)
        
        # Save button
        tk.Button(right_frame, text="Save Note", command=self._save_note, bg="#4CAF50", fg="white", font=("Arial", 11, "bold")).pack(fill=tk.X, pady=5)
    
    def _refresh_note_list(self):
        """Refresh the notes list."""
        self.notes_listbox.delete(0, tk.END)
        notes = self.manager.get_all_notes()
        self.note_ids = []
        
        for note in notes:
            note_id, title, _, _, _ = note
            self.note_ids.append(note_id)
            self.notes_listbox.insert(tk.END, title)
    
    def _on_note_select(self, event):
        """Handle note selection from list."""
        selection = self.notes_listbox.curselection()
        if not selection:
            return
        
        index = selection[0]
        note_id = self.note_ids[index]
        note = self.manager.get_note(note_id)
        
        if note:
            self.current_note_id = note[0]
            self.title_entry.delete(0, tk.END)
            self.title_entry.insert(0, note[1])
            self.content_text.delete("1.0", tk.END)
            self.content_text.insert("1.0", note[2])
    
    def _new_note(self):
        """Create a new blank note."""
        self.current_note_id = None
        self.title_entry.delete(0, tk.END)
        self.content_text.delete("1.0", tk.END)
        self.title_entry.focus()
    
    def _save_note(self):
        """Save the current note (create or update)."""
        title = self.title_entry.get()
        content = self.content_text.get("1.0", tk.END).strip()
        
        if self.current_note_id is None:
            # Create new note
            success, message, note_id = self.manager.create_note(title, content)
            if success:
                self.current_note_id = note_id
                messagebox.showinfo("Success", message)
                self._refresh_note_list()
            else:
                messagebox.showerror("Error", message)
        else:
            # Update existing note
            success, message = self.manager.update_note(self.current_note_id, title, content)
            if success:
                messagebox.showinfo("Success", message)
                self._refresh_note_list()
            else:
                messagebox.showerror("Error", message)
    
    def _delete_note(self):
        """Delete the currently selected note."""
        if self.current_note_id is None:
            messagebox.showwarning("Warning", "No note selected")
            return
        
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this note?"):
            success, message = self.manager.delete_note(self.current_note_id)
            if success:
                messagebox.showinfo("Success", message)
                self.current_note_id = None
                self.title_entry.delete(0, tk.END)
                self.content_text.delete("1.0", tk.END)
                self._refresh_note_list()
            else:
                messagebox.showerror("Error", message)
    
    def run(self):
        """Start the GUI main loop."""
        self.root.mainloop()
