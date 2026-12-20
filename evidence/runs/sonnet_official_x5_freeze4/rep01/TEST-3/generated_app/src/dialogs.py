import tkinter as tk
from tkinter import ttk
from typing import Optional
from src.models import Note


class NoteDialog(tk.Toplevel):
    """Modal dialog for creating or editing notes."""

    def __init__(self, parent, note: Optional[Note] = None):
        super().__init__(parent)
        self.note = note
        self.result: Optional[tuple[str, str]] = None

        # Configure dialog
        self.title("Edit Note" if note else "New Note")
        self.geometry("500x400")
        self.resizable(True, True)
        self.transient(parent)
        self.grab_set()

        # Create widgets
        self._create_widgets()

        # Center dialog
        self.update_idletasks()
        x = parent.winfo_x() + (parent.winfo_width() - self.winfo_width()) // 2
        y = parent.winfo_y() + (parent.winfo_height() - self.winfo_height()) // 2
        self.geometry(f"+{x}+{y}")

    def _create_widgets(self):
        """Create and layout dialog widgets."""
        # Main frame
        main_frame = ttk.Frame(self, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(1, weight=1)

        # Title
        ttk.Label(main_frame, text="Title:").grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        self.title_entry = ttk.Entry(main_frame, width=50)
        self.title_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=(0, 5))
        if self.note:
            self.title_entry.insert(0, self.note.title)

        # Content
        ttk.Label(main_frame, text="Content:").grid(row=1, column=0, sticky=(tk.W, tk.N), pady=(5, 0))
        content_frame = ttk.Frame(main_frame)
        content_frame.grid(row=1, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(5, 0))
        content_frame.columnconfigure(0, weight=1)
        content_frame.rowconfigure(0, weight=1)

        self.content_text = tk.Text(content_frame, width=50, height=15, wrap=tk.WORD)
        self.content_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        if self.note:
            self.content_text.insert("1.0", self.note.content)

        scrollbar = ttk.Scrollbar(content_frame, orient=tk.VERTICAL, command=self.content_text.yview)
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.content_text.config(yscrollcommand=scrollbar.set)

        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=2, column=0, columnspan=2, pady=(10, 0))

        ttk.Button(button_frame, text="Save", command=self._on_save).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Cancel", command=self._on_cancel).pack(side=tk.LEFT, padx=5)

        # Focus title entry
        self.title_entry.focus()

    def _on_save(self):
        """Handle save button click."""
        title = self.title_entry.get().strip()
        content = self.content_text.get("1.0", tk.END).strip()

        if not title:
            tk.messagebox.showwarning("Validation Error", "Title cannot be empty.", parent=self)
            return

        self.result = (title, content)
        self.destroy()

    def _on_cancel(self):
        """Handle cancel button click."""
        self.result = None
        self.destroy()

    def show(self) -> Optional[tuple[str, str]]:
        """Show dialog and return result."""
        self.wait_window()
        return self.result
