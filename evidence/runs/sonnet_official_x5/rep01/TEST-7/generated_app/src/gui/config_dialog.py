import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from database.models import ApiConfiguration
from api.validator import ConfigValidator

class ConfigDialog:
    def __init__(self, parent, db_manager):
        self.db_manager = db_manager
        self.api_config = ApiConfiguration(db_manager)
        self.validator = ConfigValidator()
        
        self.dialog = tk.Toplevel(parent)
        self.dialog.title('API Configuration')
        self.dialog.geometry('600x500')
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        self.create_widgets()
        self.load_current_config()
    
    def create_widgets(self):
        main_frame = ttk.Frame(self.dialog, padding='10')
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(main_frame, text='URL:').grid(row=0, column=0, sticky=tk.W, pady=5)
        self.url_entry = ttk.Entry(main_frame, width=50)
        self.url_entry.grid(row=0, column=1, sticky=tk.EW, pady=5)
        
        ttk.Label(main_frame, text='Method:').grid(row=1, column=0, sticky=tk.W, pady=5)
        self.method_var = tk.StringVar(value='GET')
        method_combo = ttk.Combobox(main_frame, textvariable=self.method_var, 
                                    values=['GET', 'POST', 'PUT', 'DELETE', 'PATCH', 'HEAD', 'OPTIONS'],
                                    state='readonly', width=15)
        method_combo.grid(row=1, column=1, sticky=tk.W, pady=5)
        
        ttk.Label(main_frame, text='Headers (key: value per line):').grid(row=2, column=0, sticky=tk.NW, pady=5)
        self.headers_text = scrolledtext.ScrolledText(main_frame, height=6, width=50)
        self.headers_text.grid(row=2, column=1, sticky=tk.EW, pady=5)
        
        ttk.Label(main_frame, text='Body:').grid(row=3, column=0, sticky=tk.NW, pady=5)
        self.body_text = scrolledtext.ScrolledText(main_frame, height=8, width=50)
        self.body_text.grid(row=3, column=1, sticky=tk.EW, pady=5)
        
        main_frame.columnconfigure(1, weight=1)
        
        button_frame = ttk.Frame(self.dialog, padding='10')
        button_frame.pack(fill=tk.X)
        
        ttk.Button(button_frame, text='Save', command=self.save_config).pack(side=tk.RIGHT, padx=5)
        ttk.Button(button_frame, text='Cancel', command=self.dialog.destroy).pack(side=tk.RIGHT)
    
    def load_current_config(self):
        config = self.api_config.get_latest()
        if config:
            self.url_entry.insert(0, config['url'])
            self.method_var.set(config['method'])
            
            if config['headers']:
                headers_text = '\n'.join([f"{k}: {v}" for k, v in config['headers'].items()])
                self.headers_text.insert('1.0', headers_text)
            
            if config['body']:
                self.body_text.insert('1.0', config['body'])
    
    def save_config(self):
        url = self.url_entry.get().strip()
        method = self.method_var.get().strip()
        headers_text = self.headers_text.get('1.0', tk.END).strip()
        body = self.body_text.get('1.0', tk.END).strip()
        
        valid, error_msg, headers_dict = self.validator.validate_config(url, method, headers_text, body)
        
        if not valid:
            messagebox.showerror('Validation Error', error_msg)
            return
        
        try:
            self.api_config.save(
                url=url,
                method=method.upper(),
                headers=headers_dict if headers_dict else None,
                body=body if body else None
            )
            messagebox.showinfo('Success', 'Configuration saved successfully')
            self.dialog.destroy()
        except Exception as e:
            messagebox.showerror('Error', f'Failed to save configuration: {str(e)}')
