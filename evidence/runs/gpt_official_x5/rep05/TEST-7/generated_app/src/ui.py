import tkinter as tk
from tkinter import ttk, messagebox
import threading
from typing import Callable, Optional


class UserInterface:
    def __init__(self, root: tk.Tk, on_fetch: Callable[[str], None]) -> None:
        self.root = root
        self.on_fetch = on_fetch

        self.root.title('API Data Viewer')
        self.root.geometry('600x400')

        self.url_label = ttk.Label(root, text='API URL:')
        self.url_label.pack(padx=10, pady=(10, 0), anchor='w')

        self.url_entry = ttk.Entry(root, width=80)
        self.url_entry.pack(padx=10, pady=5, fill='x')

        self.fetch_button = ttk.Button(root, text='Fetch Data', command=self._on_fetch_clicked)
        self.fetch_button.pack(padx=10, pady=5)

        self.text_area = tk.Text(root, wrap='word', state='disabled')
        self.text_area.pack(padx=10, pady=5, fill='both', expand=True)

    def _on_fetch_clicked(self) -> None:
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showwarning('Input Error', 'Please enter a valid API URL.')
            return
        self.set_fetching_state(True)
        # Call the callback in a background thread to avoid blocking UI
        threading.Thread(target=self.on_fetch, args=(url,), daemon=True).start()

    def set_fetching_state(self, fetching: bool) -> None:
        if fetching:
            self.fetch_button.config(state='disabled')
            self.url_entry.config(state='disabled')
        else:
            self.fetch_button.config(state='normal')
            self.url_entry.config(state='normal')

    def display_data(self, data: str) -> None:
        self.text_area.config(state='normal')
        self.text_area.delete('1.0', 'end')
        self.text_area.insert('1.0', data)
        self.text_area.config(state='disabled')

    def display_error(self, message: str) -> None:
        messagebox.showerror('Error', message)
