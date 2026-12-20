import tkinter as tk
from tkinter import ttk, messagebox
import threading


class AppUI:
    def __init__(self, root, refresh_callback):
        self.root = root
        self.refresh_callback = refresh_callback

        self.root.title("API Data Viewer")
        self.root.geometry("600x400")

        self.frame = ttk.Frame(root, padding=10)
        self.frame.pack(fill=tk.BOTH, expand=True)

        self.data_text = tk.Text(self.frame, wrap=tk.NONE, height=15)
        self.data_text.pack(fill=tk.BOTH, expand=True)

        self.status_var = tk.StringVar(value="Ready")
        self.status_label = ttk.Label(self.frame, textvariable=self.status_var)
        self.status_label.pack(fill=tk.X, pady=(5,0))

        self.refresh_button = ttk.Button(self.frame, text="Refresh Data", command=self.on_refresh)
        self.refresh_button.pack(pady=5)

    def on_refresh(self):
        self.set_status("Refreshing data...")
        self.refresh_button.config(state=tk.DISABLED)
        threading.Thread(target=self._refresh_in_background, daemon=True).start()

    def _refresh_in_background(self):
        try:
            self.refresh_callback()
            self.root.after(0, self.set_status, "Data refreshed successfully.")
        except Exception as e:
            self.root.after(0, self.set_status, f"Error: {e}")
            self.root.after(0, messagebox.showerror, "Error", f"Failed to refresh data:\n{e}")
        finally:
            self.root.after(0, self.refresh_button.config, {'state': tk.NORMAL})

    def set_status(self, message):
        self.status_var.set(message)

    def update_data_display(self, data, fetched_at):
        self.data_text.config(state=tk.NORMAL)
        self.data_text.delete(1.0, tk.END)
        if data is None:
            self.data_text.insert(tk.END, "No data available.")
        else:
            import json
            pretty = json.dumps(data, indent=2)
            self.data_text.insert(tk.END, f"Last fetched at: {fetched_at}\n\n")
            self.data_text.insert(tk.END, pretty)
        self.data_text.config(state=tk.DISABLED)


def run_app(refresh_callback, initial_data, initial_fetched_at):
    root = tk.Tk()
    app_ui = AppUI(root, refresh_callback)
    app_ui.update_data_display(initial_data, initial_fetched_at)
    return root, app_ui
