import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
from src.ui.config_dialog import ConfigDialog
from src.ui.history_view import HistoryView
from src.services.api_service import ApiService
from src.persistence.config_repository import ConfigRepository
from src.persistence.data_repository import DataRepository


class MainWindow:
    """Main application window with fetch button and data display."""
    
    def __init__(self, root):
        self.root = root
        self.root.title("API Data Fetcher")
        self.root.geometry("900x700")
        
        self.api_service = ApiService()
        self.config_repo = ConfigRepository()
        self.data_repo = DataRepository()
        
        self._create_widgets()
        self._check_configuration()
    
    def _create_widgets(self):
        """Create main window widgets."""
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        title_label = ttk.Label(
            main_frame,
            text="API Data Fetcher",
            font=('Arial', 16, 'bold')
        )
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 10))
        
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=1, column=0, columnspan=3, pady=(0, 10))
        
        self.fetch_button = ttk.Button(
            button_frame,
            text="Fetch Data",
            command=self._on_fetch,
            width=15
        )
        self.fetch_button.pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            button_frame,
            text="Configure",
            command=self._on_configure,
            width=15
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            button_frame,
            text="View History",
            command=self._on_view_history,
            width=15
        ).pack(side=tk.LEFT, padx=5)
        
        self.status_label = ttk.Label(main_frame, text="Ready", foreground="blue")
        self.status_label.grid(row=2, column=0, columnspan=3, sticky=tk.W, pady=(0, 5))
        
        ttk.Label(main_frame, text="Current Configuration:").grid(
            row=3, column=0, sticky=tk.W, pady=(5, 0)
        )
        
        self.config_text = tk.Text(main_frame, height=3, wrap=tk.WORD, font=('Courier', 9))
        self.config_text.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        self.config_text.config(state=tk.DISABLED)
        
        ttk.Label(main_frame, text="Latest Response:").grid(
            row=5, column=0, sticky=tk.W, pady=(5, 0)
        )
        
        self.response_text = scrolledtext.ScrolledText(
            main_frame,
            height=20,
            wrap=tk.WORD,
            font=('Courier', 9)
        )
        self.response_text.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(6, weight=1)
    
    def _check_configuration(self):
        """Check if configuration exists and update display."""
        config = self.config_repo.get_active_config()
        if config:
            self._update_config_display(config)
            self.fetch_button.config(state=tk.NORMAL)
        else:
            self._update_config_display(None)
            self.fetch_button.config(state=tk.DISABLED)
            self.status_label.config(text="Please configure API settings", foreground="red")
    
    def _update_config_display(self, config):
        """Update configuration display."""
        self.config_text.config(state=tk.NORMAL)
        self.config_text.delete('1.0', tk.END)
        
        if config:
            lines = [
                f"URL: {config.api_url}",
                f"API Key: {'*' * 8 if config.api_key else 'Not set'}",
                f"Timeout: {config.timeout_seconds} seconds"
            ]
            self.config_text.insert('1.0', '\n'.join(lines))
        else:
            self.config_text.insert('1.0', "No configuration set")
        
        self.config_text.config(state=tk.DISABLED)
    
    def _on_configure(self):
        """Open configuration dialog."""
        dialog = ConfigDialog(self.root)
        if dialog.get_result():
            self._check_configuration()
            self.status_label.config(text="Configuration saved", foreground="green")
    
    def _on_fetch(self):
        """Fetch data from API."""
        config = self.config_repo.get_active_config()
        if not config:
            messagebox.showerror("Error", "No configuration found")
            return
        
        self.status_label.config(text="Fetching data...", foreground="blue")
        self.fetch_button.config(state=tk.DISABLED)
        self.root.update()
        
        try:
            fetched_data = self.api_service.fetch_data(config)
            saved_data = self.data_repo.save_fetched_data(fetched_data)
            
            self.response_text.delete('1.0', tk.END)
            
            response_lines = [
                f"Timestamp: {saved_data.timestamp.strftime('%Y-%m-%d %H:%M:%S')}",
                f"URL: {saved_data.url}",
                f"Status Code: {saved_data.status_code}",
            ]
            
            if saved_data.error_message:
                response_lines.append(f"Error: {saved_data.error_message}")
                self.status_label.config(text="Fetch completed with errors", foreground="orange")
            else:
                self.status_label.config(text="Fetch completed successfully", foreground="green")
            
            response_lines.append("\nResponse Body:")
            response_lines.append("-" * 80)
            response_lines.append(saved_data.response_body)
            
            self.response_text.insert('1.0', '\n'.join(response_lines))
        
        except Exception as e:
            messagebox.showerror("Error", f"Failed to fetch data: {str(e)}")
            self.status_label.config(text="Fetch failed", foreground="red")
        
        finally:
            self.fetch_button.config(state=tk.NORMAL)
    
    def _on_view_history(self):
        """Open history view window."""
        HistoryView(self.root)
