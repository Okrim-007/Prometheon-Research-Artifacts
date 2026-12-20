import tkinter as tk
from tkinter import ttk, scrolledtext
from src.persistence.data_repository import DataRepository


class HistoryView:
    """History view window displaying past fetched data."""
    
    def __init__(self, parent):
        self.parent = parent
        self.data_repo = DataRepository()
        
        self.window = tk.Toplevel(parent)
        self.window.title("Fetch History")
        self.window.geometry("800x600")
        
        self._create_widgets()
        self._load_history()
    
    def _create_widgets(self):
        """Create window widgets."""
        main_frame = ttk.Frame(self.window, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        ttk.Label(main_frame, text="Fetch History", font=('Arial', 14, 'bold')).grid(
            row=0, column=0, sticky=tk.W, pady=(0, 10)
        )
        
        list_frame = ttk.Frame(main_frame)
        list_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL)
        
        self.history_listbox = tk.Listbox(
            list_frame,
            yscrollcommand=scrollbar.set,
            height=10,
            font=('Courier', 9)
        )
        scrollbar.config(command=self.history_listbox.yview)
        
        self.history_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.history_listbox.bind('<<ListboxSelect>>', self._on_select)
        
        ttk.Label(main_frame, text="Response Details:").grid(
            row=2, column=0, sticky=tk.W, pady=(10, 5)
        )
        
        self.detail_text = scrolledtext.ScrolledText(
            main_frame,
            height=15,
            wrap=tk.WORD,
            font=('Courier', 9)
        )
        self.detail_text.grid(row=3, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=4, column=0, pady=(10, 0))
        
        ttk.Button(button_frame, text="Refresh", command=self._load_history).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Close", command=self.window.destroy).pack(side=tk.LEFT, padx=5)
        
        self.window.columnconfigure(0, weight=1)
        self.window.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(1, weight=1)
        main_frame.rowconfigure(3, weight=2)
    
    def _load_history(self):
        """Load and display fetch history."""
        self.history_listbox.delete(0, tk.END)
        self.detail_text.delete('1.0', tk.END)
        
        self.history_data = self.data_repo.get_all_fetched_data()
        
        for data in self.history_data:
            timestamp_str = data.timestamp.strftime('%Y-%m-%d %H:%M:%S')
            status_str = f"[{data.status_code}]" if data.status_code > 0 else "[ERR]"
            display_text = f"{timestamp_str} {status_str} {data.url[:50]}"
            self.history_listbox.insert(tk.END, display_text)
    
    def _on_select(self, event):
        """Handle selection in history list."""
        selection = self.history_listbox.curselection()
        if not selection:
            return
        
        index = selection[0]
        data = self.history_data[index]
        
        self.detail_text.delete('1.0', tk.END)
        
        details = []
        details.append(f"Timestamp: {data.timestamp.strftime('%Y-%m-%d %H:%M:%S')}")
        details.append(f"URL: {data.url}")
        details.append(f"Status Code: {data.status_code}")
        
        if data.error_message:
            details.append(f"Error: {data.error_message}")
        
        details.append("\nResponse Body:")
        details.append("-" * 80)
        details.append(data.response_body[:5000])
        
        if len(data.response_body) > 5000:
            details.append("\n... (truncated)")
        
        self.detail_text.insert('1.0', '\n'.join(details))
