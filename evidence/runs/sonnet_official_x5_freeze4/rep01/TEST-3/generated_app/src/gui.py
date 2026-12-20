import tkinter as tk
from tkinter import ttk, messagebox
from typing import Optional
from src.database import get_all_notes, create_note, update_note, delete_note, get_note_by_id
from src.models import Note
from src.dialogs import NoteDialog


class NotesApp:
    """Main application window for the notes manager."""

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Notes Manager")
        self.root.geometry("800x600")

        self.selected_note_id: Optional[int] = None
        self.notes: list[Note] = []

        self._create_widgets()
        self._refresh_notes()

    def _create_widgets(self):
        """Create and layout main window widgets."""
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(0, weight=1)

        # Left panel - Note list
        left_frame = ttk.Frame(main_frame)
        left_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 10))
        left_frame.columnconfigure(0, weight=1)
        left_frame.rowconfigure(1, weight=1)

        ttk.Label(left_frame, text="Notes", font=("Arial", 12, "bold")).grid(row=0, column=0, sticky=tk.W, pady=(0, 5))

        # Listbox with scrollbar
        list_frame = ttk.Frame(left_frame)
        list_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)

        self.notes_listbox = tk.Listbox(list_frame, width=30)
        self.notes_listbox.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        self.notes_listbox.bind("<<ListboxSelect>>", self._on_note_select)

        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.notes_listbox.yview)
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.notes_listbox.config(yscrollcommand=scrollbar.set)

        # Buttons
        button_frame = ttk.Frame(left_frame)
        button_frame.grid(row=2, column=0, pady=(10, 0))

        ttk.Button(button_frame, text="New", command=self._on_new_note).pack(side=tk.LEFT, padx=2)
        ttk.Button(button_frame, text="Edit", command=self._on_edit_note).pack(side=tk.LEFT, padx=2)
        ttk.Button(button_frame, text="Delete", command=self._on_delete_note).pack(side=tk.LEFT, padx=2)

        # Right panel - Note content
        right_frame = ttk.Frame(main_frame)
        right_frame.grid(row=0, column=1, sticky=(tk.W, tk.E, tk.N, tk.S))
        right_frame.columnconfigure(0, weight=1)
        right_frame.rowconfigure(1, weight=1)

        self.title_label = ttk.Label(right_frame, text="Select a note", font=("Arial", 14, "bold"))
        self.title_label.grid(row=0, column=0, sticky=tk.W, pady=(0, 10))

        # Content text with scrollbar
        content_frame = ttk.Frame(right_frame)
        content_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        content_frame.columnconfigure(0, weight=1)
        content_frame.rowconfigure(0, weight=1)

        self.content_text = tk.Text(content_frame, wrap=tk.WORD, state=tk.DISABLED)
        self.content_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        content_scrollbar = ttk.Scrollbar(content_frame, orient=tk.VERTICAL, command=self.content_text.yview)
        content_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.content_text.config(yscrollcommand=content_scrollbar.set)

    def _refresh_notes(self):
        """Refresh the notes list from database."""
        self.notes = get_all_notes()
        self.notes_listbox.delete(0, tk.END)
        for note in self.notes:
            self.notes_listbox.insert(tk.END, note.title)

    def _on_note_select(self, event):
        """Handle note selection from listbox."""
        selection = self.notes_listbox.curselection()
        if not selection:
            return

        index = selection[0]
        note = self.notes[index]
        self.selected_note_id = note.id

        # Update content display
        self.title_label.config(text=note.title)
        self.content_text.config(state=tk.NORMAL)
        self.content_text.delete("1.0", tk.END)
        self.content_text.insert("1.0", note.content)
        self.content_text.config(state=tk.DISABLED)

    def _on_new_note(self):
        """Handle new note button click."""
        dialog = NoteDialog(self.root)
        result = dialog.show()

        if result:
            title, content = result
            create_note(title, content)
            self._refresh_notes()

    def _on_edit_note(self):
        """Handle edit note button click."""
        if self.selected_note_id is None:
            messagebox.showwarning("No Selection", "Please select a note to edit.")
            return

        note = get_note_by_id(self.selected_note_id)
        if not note:
            messagebox.showerror("Error", "Note not found.")
            return

        dialog = NoteDialog(self.root, note)
        result = dialog.show()

        if result:
            title, content = result
            update_note(self.selected_note_id, title, content)
            self._refresh_notes()
            # Reselect the edited note
            for i, n in enumerate(self.notes):
                if n.id == self.selected_note_id:
                    self.notes_listbox.selection_set(i)
                    self._on_note_select(None)
                    break

    def _on_delete_note(self):
        """Handle delete note button click."""
        if self.selected_note_id is None:
            messagebox.showwarning("No Selection", "Please select a note to delete.")
            return

        note = get_note_by_id(self.selected_note_id)
        if not note:
            messagebox.showerror("Error", "Note not found.")
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Are you sure you want to delete '{note.title}'?"
        )

        if confirm:
            delete_note(self.selected_note_id)
            self.selected_note_id = None
            self.title_label.config(text="Select a note")
            self.content_text.config(state=tk.NORMAL)
            self.content_text.delete("1.0", tk.END)
            self.content_text.config(state=tk.DISABLED)
            self._refresh_notes()

    def run(self):
        """Start the application main loop."""
        self.root.mainloop()
