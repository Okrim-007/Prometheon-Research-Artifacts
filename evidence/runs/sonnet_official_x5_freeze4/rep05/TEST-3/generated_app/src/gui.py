import tkinter as tk
from tkinter import ttk, messagebox
from typing import Optional
from src.database import get_all_notes, create_note, update_note, delete_note, get_note_by_id
from src.models import Note
from src.dialogs import CreateNoteDialog, EditNoteDialog, ConfirmDeleteDialog


class MainWindow:
    """Main application window with note list and action buttons."""
    
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Notes Application")
        self.root.geometry("800x600")
        
        self.selected_note_id: Optional[int] = None
        
        self._create_widgets()
        self._load_notes()
    
    def _create_widgets(self):
        """Create and layout all GUI widgets."""
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(main_frame, text="My Notes", font=("Arial", 16, "bold"))
        title_label.pack(pady=(0, 10))
        
        # Button frame
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Button(button_frame, text="New Note", command=self.on_create_note).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(button_frame, text="Edit Note", command=self.on_edit_note).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(button_frame, text="Delete Note", command=self.on_delete_note).pack(side=tk.LEFT, padx=(0, 5))
        ttk.Button(button_frame, text="Refresh", command=self._load_notes).pack(side=tk.LEFT)
        
        # Notes list frame
        list_frame = ttk.Frame(main_frame)
        list_frame.pack(fill=tk.BOTH, expand=True)
        
        # Treeview for notes
        columns = ("title", "updated")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings", selectmode="browse")
        self.tree.heading("title", text="Title")
        self.tree.heading("updated", text="Last Updated")
        self.tree.column("title", width=500)
        self.tree.column("updated", width=200)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Bind selection event
        self.tree.bind("<<TreeviewSelect>>", self.on_select_note)
        self.tree.bind("<Double-1>", lambda e: self.on_edit_note())
    
    def _load_notes(self):
        """Load all notes from database and populate the list."""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Load notes
        notes = get_all_notes()
        
        for note in notes:
            updated_str = note.updated_at.strftime("%Y-%m-%d %H:%M:%S")
            self.tree.insert("", tk.END, iid=str(note.id), values=(note.title, updated_str))
    
    def on_select_note(self, event):
        """Handle note selection in the list."""
        selection = self.tree.selection()
        if selection:
            self.selected_note_id = int(selection[0])
        else:
            self.selected_note_id = None
    
    def on_create_note(self):
        """Handle create note button click."""
        dialog = CreateNoteDialog(self.root)
        result = dialog.show()
        
        if result:
            title, content = result
            create_note(title, content)
            self._load_notes()
            messagebox.showinfo("Success", "Note created successfully.")
    
    def on_edit_note(self):
        """Handle edit note button click."""
        if not self.selected_note_id:
            messagebox.showwarning("No Selection", "Please select a note to edit.")
            return
        
        note = get_note_by_id(self.selected_note_id)
        if not note:
            messagebox.showerror("Error", "Note not found.")
            return
        
        dialog = EditNoteDialog(self.root, note)
        result = dialog.show()
        
        if result:
            title, content = result
            update_note(self.selected_note_id, title, content)
            self._load_notes()
            messagebox.showinfo("Success", "Note updated successfully.")
    
    def on_delete_note(self):
        """Handle delete note button click."""
        if not self.selected_note_id:
            messagebox.showwarning("No Selection", "Please select a note to delete.")
            return
        
        note = get_note_by_id(self.selected_note_id)
        if not note:
            messagebox.showerror("Error", "Note not found.")
            return
        
        dialog = ConfirmDeleteDialog(self.root, note)
        confirmed = dialog.show()
        
        if confirmed:
            delete_note(self.selected_note_id)
            self.selected_note_id = None
            self._load_notes()
            messagebox.showinfo("Success", "Note deleted successfully.")
