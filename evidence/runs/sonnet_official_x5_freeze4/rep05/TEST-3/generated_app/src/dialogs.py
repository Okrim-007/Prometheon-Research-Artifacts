import tkinter as tk
from tkinter import ttk, messagebox
from typing import Optional, Tuple
from src.models import Note


class CreateNoteDialog:
    """Modal dialog for creating a new note."""
    
    def __init__(self, parent):
        self.result = None
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Create New Note")
        self.dialog.geometry("500x400")
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        # Title
        title_frame = ttk.Frame(self.dialog, padding="10")
        title_frame.pack(fill=tk.X)
        
        ttk.Label(title_frame, text="Title:").pack(anchor=tk.W)
        self.title_entry = ttk.Entry(title_frame, width=50)
        self.title_entry.pack(fill=tk.X, pady=(5, 0))
        self.title_entry.focus()
        
        # Content
        content_frame = ttk.Frame(self.dialog, padding="10")
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(content_frame, text="Content:").pack(anchor=tk.W)
        self.content_text = tk.Text(content_frame, width=50, height=15, wrap=tk.WORD)
        self.content_text.pack(fill=tk.BOTH, expand=True, pady=(5, 0))
        
        # Buttons
        button_frame = ttk.Frame(self.dialog, padding="10")
        button_frame.pack(fill=tk.X)
        
        ttk.Button(button_frame, text="Create", command=self.on_create).pack(side=tk.RIGHT, padx=(5, 0))
        ttk.Button(button_frame, text="Cancel", command=self.on_cancel).pack(side=tk.RIGHT)
        
        # Center dialog
        self.dialog.update_idletasks()
        x = (self.dialog.winfo_screenwidth() // 2) - (self.dialog.winfo_width() // 2)
        y = (self.dialog.winfo_screenheight() // 2) - (self.dialog.winfo_height() // 2)
        self.dialog.geometry(f"+{x}+{y}")
    
    def on_create(self):
        title = self.title_entry.get().strip()
        content = self.content_text.get("1.0", tk.END).strip()
        
        if not title:
            messagebox.showwarning("Validation Error", "Title cannot be empty.", parent=self.dialog)
            return
        
        if not content:
            messagebox.showwarning("Validation Error", "Content cannot be empty.", parent=self.dialog)
            return
        
        self.result = (title, content)
        self.dialog.destroy()
    
    def on_cancel(self):
        self.dialog.destroy()
    
    def show(self) -> Optional[Tuple[str, str]]:
        """Show dialog and return (title, content) or None if cancelled."""
        self.dialog.wait_window()
        return self.result


class EditNoteDialog:
    """Modal dialog for editing an existing note."""
    
    def __init__(self, parent, note: Note):
        self.note = note
        self.result = None
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Edit Note")
        self.dialog.geometry("500x400")
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        # Title
        title_frame = ttk.Frame(self.dialog, padding="10")
        title_frame.pack(fill=tk.X)
        
        ttk.Label(title_frame, text="Title:").pack(anchor=tk.W)
        self.title_entry = ttk.Entry(title_frame, width=50)
        self.title_entry.pack(fill=tk.X, pady=(5, 0))
        self.title_entry.insert(0, note.title)
        self.title_entry.focus()
        
        # Content
        content_frame = ttk.Frame(self.dialog, padding="10")
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(content_frame, text="Content:").pack(anchor=tk.W)
        self.content_text = tk.Text(content_frame, width=50, height=15, wrap=tk.WORD)
        self.content_text.pack(fill=tk.BOTH, expand=True, pady=(5, 0))
        self.content_text.insert("1.0", note.content)
        
        # Buttons
        button_frame = ttk.Frame(self.dialog, padding="10")
        button_frame.pack(fill=tk.X)
        
        ttk.Button(button_frame, text="Save", command=self.on_save).pack(side=tk.RIGHT, padx=(5, 0))
        ttk.Button(button_frame, text="Cancel", command=self.on_cancel).pack(side=tk.RIGHT)
        
        # Center dialog
        self.dialog.update_idletasks()
        x = (self.dialog.winfo_screenwidth() // 2) - (self.dialog.winfo_width() // 2)
        y = (self.dialog.winfo_screenheight() // 2) - (self.dialog.winfo_height() // 2)
        self.dialog.geometry(f"+{x}+{y}")
    
    def on_save(self):
        title = self.title_entry.get().strip()
        content = self.content_text.get("1.0", tk.END).strip()
        
        if not title:
            messagebox.showwarning("Validation Error", "Title cannot be empty.", parent=self.dialog)
            return
        
        if not content:
            messagebox.showwarning("Validation Error", "Content cannot be empty.", parent=self.dialog)
            return
        
        self.result = (title, content)
        self.dialog.destroy()
    
    def on_cancel(self):
        self.dialog.destroy()
    
    def show(self) -> Optional[Tuple[str, str]]:
        """Show dialog and return (title, content) or None if cancelled."""
        self.dialog.wait_window()
        return self.result


class ConfirmDeleteDialog:
    """Modal dialog for confirming note deletion."""
    
    def __init__(self, parent, note: Note):
        self.result = False
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Confirm Delete")
        self.dialog.geometry("400x150")
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        # Message
        message_frame = ttk.Frame(self.dialog, padding="20")
        message_frame.pack(fill=tk.BOTH, expand=True)
        
        message = f"Are you sure you want to delete the note:\n\n\"{note.title}\"?"
        ttk.Label(message_frame, text=message, wraplength=350).pack()
        
        # Buttons
        button_frame = ttk.Frame(self.dialog, padding="10")
        button_frame.pack(fill=tk.X)
        
        ttk.Button(button_frame, text="Delete", command=self.on_delete).pack(side=tk.RIGHT, padx=(5, 0))
        ttk.Button(button_frame, text="Cancel", command=self.on_cancel).pack(side=tk.RIGHT)
        
        # Center dialog
        self.dialog.update_idletasks()
        x = (self.dialog.winfo_screenwidth() // 2) - (self.dialog.winfo_width() // 2)
        y = (self.dialog.winfo_screenheight() // 2) - (self.dialog.winfo_height() // 2)
        self.dialog.geometry(f"+{x}+{y}")
    
    def on_delete(self):
        self.result = True
        self.dialog.destroy()
    
    def on_cancel(self):
        self.dialog.destroy()
    
    def show(self) -> bool:
        """Show dialog and return True if confirmed, False otherwise."""
        self.dialog.wait_window()
        return self.result
