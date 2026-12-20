import tkinter as tk
from tkinter import ttk, messagebox
import threading


def run_ui(fetch_callback):
    """Run the Tkinter UI. fetch_callback is called to fetch data in background."""
    root = tk.Tk()
    root.title("API Data Viewer")
    root.geometry("600x400")

    frame = ttk.Frame(root, padding=10)
    frame.pack(fill=tk.BOTH, expand=True)

    text = tk.Text(frame, wrap=tk.WORD, state=tk.DISABLED)
    text.pack(fill=tk.BOTH, expand=True)

    def set_text(content):
        text.config(state=tk.NORMAL)
        text.delete(1.0, tk.END)
        text.insert(tk.END, content)
        text.config(state=tk.DISABLED)

    def on_fetch():
        btn_fetch.config(state=tk.DISABLED)
        set_text("Fetching data, please wait...")

        def worker():
            try:
                data = fetch_callback()
                if data is None:
                    content = "No data available."
                else:
                    import json
                    content = json.dumps(data, indent=2)
            except Exception as e:
                content = f"Error fetching data:\n{e}"
            def update_ui():
                set_text(content)
                btn_fetch.config(state=tk.NORMAL)
            root.after(0, update_ui)

        threading.Thread(target=worker, daemon=True).start()

    btn_fetch = ttk.Button(frame, text="Fetch Data", command=on_fetch)
    btn_fetch.pack(pady=5)

    # Load cached data on start
    def load_cached():
        try:
            data = fetch_callback(cached_only=True)
            if data is None:
                set_text("No cached data available.")
            else:
                import json
                set_text(json.dumps(data, indent=2))
        except Exception as e:
            set_text(f"Error loading cached data:\n{e}")

    load_cached()

    root.mainloop()
