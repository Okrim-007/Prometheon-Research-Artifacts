import tkinter as tk
from tkinter import scrolledtext
import threading


class UserInterface:
    def __init__(self, on_refresh_callback):
        self.root = tk.Tk()
        self.root.title('API Data Viewer')

        self.text_area = scrolledtext.ScrolledText(self.root, width=80, height=20, state='disabled')
        self.text_area.pack(padx=10, pady=10)

        self.refresh_button = tk.Button(self.root, text='Refresh Data', command=self._on_refresh)
        self.refresh_button.pack(pady=(0, 10))

        self.on_refresh_callback = on_refresh_callback

    def _on_refresh(self):
        # Disable button to prevent multiple clicks
        self.refresh_button.config(state='disabled')
        threading.Thread(target=self._refresh_thread, daemon=True).start()

    def _refresh_thread(self):
        try:
            self.on_refresh_callback()
        finally:
            # Re-enable button in main thread
            self.root.after(0, lambda: self.refresh_button.config(state='normal'))

    def update_display(self, text: str) -> None:
        self.text_area.config(state='normal')
        self.text_area.delete('1.0', tk.END)
        self.text_area.insert(tk.END, text)
        self.text_area.config(state='disabled')

    def run(self) -> None:
        self.root.mainloop()
