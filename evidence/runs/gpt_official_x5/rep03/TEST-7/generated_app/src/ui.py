import tkinter as tk
from tkinter import scrolledtext
import threading


class UserInterface:
    def __init__(self, root, on_refresh_callback):
        self.root = root
        self.on_refresh_callback = on_refresh_callback

        self.root.title("API Data Viewer")
        self.root.geometry("600x400")

        self.text_area = scrolledtext.ScrolledText(self.root, wrap=tk.WORD, state=tk.DISABLED)
        self.text_area.pack(expand=True, fill=tk.BOTH, padx=10, pady=10)

        self.refresh_button = tk.Button(self.root, text="Refresh Data", command=self._on_refresh_clicked)
        self.refresh_button.pack(pady=(0, 10))

    def _on_refresh_clicked(self):
        # Disable button to prevent multiple clicks
        self.refresh_button.config(state=tk.DISABLED)
        # Run the refresh callback in a separate thread to keep UI responsive
        threading.Thread(target=self._refresh_thread, daemon=True).start()

    def _refresh_thread(self):
        try:
            self.on_refresh_callback()
        finally:
            # Re-enable button in the main thread
            self.root.after(0, lambda: self.refresh_button.config(state=tk.NORMAL))

    def update_display(self, text: str):
        self.text_area.config(state=tk.NORMAL)
        self.text_area.delete(1.0, tk.END)
        self.text_area.insert(tk.END, text)
        self.text_area.config(state=tk.DISABLED)
