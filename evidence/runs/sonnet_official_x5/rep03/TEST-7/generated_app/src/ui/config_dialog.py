import tkinter as tk
from tkinter import ttk, messagebox
from typing import Optional
from src.persistence.config_repository import ConfigRepository
from src.models.api_configuration import ApiConfiguration


class ConfigDialog:
    """Configuration dialog for API settings."""
    
    def __init__(self, parent):
        self.parent = parent
        self.config_repo = ConfigRepository()
        self.result = None
        
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("API Configuration")
        self.dialog.geometry("500x250")
        self.dialog.transient(parent)
        self.dialog.grab_set()
        
        self._create_widgets()
        self._load_current_config()
        
        self.dialog.protocol("WM_DELETE_WINDOW", self._on_cancel)
        
        self.dialog.wait_window()
    
    def _create_widgets(self):
        """Create dialog widgets."""
        main_frame = ttk.Frame(self.dialog, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        ttk.Label(main_frame, text="API URL:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.url_entry = ttk.Entry(main_frame, width=50)
        self.url_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Label(main_frame, text="API Key (optional):").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.key_entry = ttk.Entry(main_frame, width=50, show="*")
        self.key_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Label(main_frame, text="Timeout (seconds):").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.timeout_entry = ttk.Entry(main_frame, width=10)
        self.timeout_entry.grid(row=2, column=1, sticky=tk.W, pady=5)
        self.timeout_entry.insert(0, "30")
        
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=3, column=0, columnspan=2, pady=20)
        
        ttk.Button(button_frame, text="Save", command=self._on_save).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Cancel", command=self._on_cancel).pack(side=tk.LEFT, padx=5)
        
        main_frame.columnconfigure(1, weight=1)
    
    def _load_current_config(self):
        """Load current configuration if exists."""
        config = self.config_repo.get_active_config()
        if config:
            self.url_entry.insert(0, config.api_url)
            if config.api_key:
                self.key_entry.insert(0, config.api_key)
            self.timeout_entry.delete(0, tk.END)
            self.timeout_entry.insert(0, str(config.timeout_seconds))
    
    def _on_save(self):
        """Save configuration."""
        url = self.url_entry.get().strip()
        api_key = self.key_entry.get().strip() or None
        timeout_str = self.timeout_entry.get().strip()
        
        if not url:
            messagebox.showerror("Validation Error", "API URL is required")
            return
        
        try:
            timeout = int(timeout_str)
            if timeout <= 0:
                raise ValueError()
        except ValueError:
            messagebox.showerror("Validation Error", "Timeout must be a positive integer")
            return
        
        try:
            existing_config = self.config_repo.get_active_config()
            
            if existing_config:
                existing_config.api_url = url
                existing_config.api_key = api_key
                existing_config.timeout_seconds = timeout
                self.config_repo.update_config(existing_config)
                self.result = existing_config
            else:
                config = ApiConfiguration(
                    id=None,
                    api_url=url,
                    api_key=api_key,
                    timeout_seconds=timeout
                )
                self.result = self.config_repo.save_config(config)
            
            self.dialog.destroy()
        
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save configuration: {str(e)}")
    
    def _on_cancel(self):
        """Cancel dialog."""
        self.result = None
        self.dialog.destroy()
    
    def get_result(self) -> Optional[ApiConfiguration]:
        """Get the saved configuration result."""
        return self.result
