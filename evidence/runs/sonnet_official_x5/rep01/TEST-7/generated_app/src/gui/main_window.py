import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from gui.config_dialog import ConfigDialog
from gui.history_window import HistoryWindow
from database.models import ApiConfiguration, FetchHistory
from api.client import ApiClient

class MainWindow:
    def __init__(self, root, db_manager):
        self.root = root
        self.db_manager = db_manager
        self.api_config = ApiConfiguration(db_manager)
        self.fetch_history = FetchHistory(db_manager)
        self.api_client = ApiClient()
        
        self.root.title('API Fetch Tool')
        self.root.geometry('800x600')
        
        self.create_menu()
        self.create_widgets()
    
    def create_menu(self):
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label='File', menu=file_menu)
        file_menu.add_command(label='Configure API', command=self.open_config_dialog)
        file_menu.add_separator()
        file_menu.add_command(label='Exit', command=self.root.quit)
        
        view_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label='View', menu=view_menu)
        view_menu.add_command(label='History', command=self.open_history_window)
    
    def create_widgets(self):
        top_frame = ttk.Frame(self.root, padding='10')
        top_frame.pack(fill=tk.X)
        
        self.fetch_button = ttk.Button(top_frame, text='Fetch', command=self.perform_fetch)
        self.fetch_button.pack(side=tk.LEFT, padx=5)
        
        self.status_label = ttk.Label(top_frame, text='Ready')
        self.status_label.pack(side=tk.LEFT, padx=5)
        
        display_frame = ttk.Frame(self.root, padding='10')
        display_frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(display_frame, text='Response:').pack(anchor=tk.W)
        
        self.response_text = scrolledtext.ScrolledText(display_frame, wrap=tk.WORD, height=20)
        self.response_text.pack(fill=tk.BOTH, expand=True)
    
    def open_config_dialog(self):
        ConfigDialog(self.root, self.db_manager)
    
    def open_history_window(self):
        HistoryWindow(self.root, self.db_manager)
    
    def perform_fetch(self):
        config = self.api_config.get_latest()
        
        if not config:
            messagebox.showwarning('No Configuration', 'Please configure the API first (File > Configure API)')
            return
        
        self.status_label.config(text='Fetching...')
        self.fetch_button.config(state='disabled')
        self.root.update()
        
        try:
            result = self.api_client.fetch(
                url=config['url'],
                method=config['method'],
                headers=config['headers'],
                body=config['body']
            )
            
            if result['success']:
                self.fetch_history.save(
                    config_id=config['id'],
                    status_code=result['status_code'],
                    response_data=result['data']
                )
                
                self.response_text.delete('1.0', tk.END)
                self.response_text.insert('1.0', result['data'])
                self.status_label.config(text=f'Success - Status: {result["status_code"]}')
            else:
                self.fetch_history.save(
                    config_id=config['id'],
                    status_code=result['status_code'],
                    response_data=result['data'],
                    error_message=result['error']
                )
                
                self.response_text.delete('1.0', tk.END)
                error_display = f"Error: {result['error']}\n\n"
                if result['data']:
                    error_display += f"Response Data:\n{result['data']}"
                self.response_text.insert('1.0', error_display)
                self.status_label.config(text='Error')
        
        except Exception as e:
            self.fetch_history.save(
                config_id=config['id'],
                error_message=str(e)
            )
            messagebox.showerror('Error', f'Unexpected error: {str(e)}')
            self.status_label.config(text='Error')
        
        finally:
            self.fetch_button.config(state='normal')
