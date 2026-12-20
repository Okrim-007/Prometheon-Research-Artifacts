import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
from database.models import FetchHistory

class HistoryWindow:
    def __init__(self, parent, db_manager):
        self.db_manager = db_manager
        self.fetch_history = FetchHistory(db_manager)
        
        self.window = tk.Toplevel(parent)
        self.window.title('Fetch History')
        self.window.geometry('900x600')
        self.window.transient(parent)
        
        self.create_widgets()
        self.load_history()
    
    def create_widgets(self):
        list_frame = ttk.Frame(self.window, padding='10')
        list_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        ttk.Label(list_frame, text='Fetch History:').pack(anchor=tk.W)
        
        tree_scroll = ttk.Scrollbar(list_frame)
        tree_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.history_tree = ttk.Treeview(list_frame, columns=('timestamp', 'method', 'url', 'status'),
                                         show='headings', yscrollcommand=tree_scroll.set)
        tree_scroll.config(command=self.history_tree.yview)
        
        self.history_tree.heading('timestamp', text='Timestamp')
        self.history_tree.heading('method', text='Method')
        self.history_tree.heading('url', text='URL')
        self.history_tree.heading('status', text='Status')
        
        self.history_tree.column('timestamp', width=150)
        self.history_tree.column('method', width=70)
        self.history_tree.column('url', width=300)
        self.history_tree.column('status', width=80)
        
        self.history_tree.pack(fill=tk.BOTH, expand=True)
        self.history_tree.bind('<<TreeviewSelect>>', self.on_select)
        
        detail_frame = ttk.Frame(self.window, padding='10')
        detail_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        ttk.Label(detail_frame, text='Details:').pack(anchor=tk.W)
        
        self.detail_text = scrolledtext.ScrolledText(detail_frame, wrap=tk.WORD, width=40)
        self.detail_text.pack(fill=tk.BOTH, expand=True)
    
    def load_history(self):
        for item in self.history_tree.get_children():
            self.history_tree.delete(item)
        
        history_records = self.fetch_history.get_all()
        
        for record in history_records:
            status_display = ''
            if record['error_message']:
                status_display = 'Error'
            elif record['status_code']:
                status_display = str(record['status_code'])
            else:
                status_display = 'Unknown'
            
            self.history_tree.insert('', tk.END, iid=record['id'],
                                    values=(record['timestamp'], record['method'], 
                                           record['url'], status_display))
    
    def on_select(self, event):
        selection = self.history_tree.selection()
        if not selection:
            return
        
        history_id = int(selection[0])
        record = self.fetch_history.get_by_id(history_id)
        
        if not record:
            return
        
        self.detail_text.delete('1.0', tk.END)
        
        details = f"Timestamp: {record['timestamp']}\n"
        details += f"URL: {record['url']}\n"
        details += f"Method: {record['method']}\n\n"
        
        if record['headers']:
            details += "Headers:\n"
            for key, value in record['headers'].items():
                details += f"  {key}: {value}\n"
            details += "\n"
        
        if record['body']:
            details += f"Body:\n{record['body']}\n\n"
        
        if record['status_code']:
            details += f"Status Code: {record['status_code']}\n\n"
        
        if record['error_message']:
            details += f"Error: {record['error_message']}\n\n"
        
        if record['response_data']:
            details += f"Response Data:\n{record['response_data']}"
        
        self.detail_text.insert('1.0', details)
