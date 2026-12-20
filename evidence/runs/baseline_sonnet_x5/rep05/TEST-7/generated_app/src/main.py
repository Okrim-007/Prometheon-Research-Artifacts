import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import urllib.request
import json
import threading

class APIFetcherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("API Data Fetcher")
        self.root.geometry("800x600")
        
        main_frame = ttk.Frame(root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        root.columnconfigure(0, weight=1)
        root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        ttk.Label(main_frame, text="API URL:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.url_entry = ttk.Entry(main_frame, width=60)
        self.url_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=5, padx=5)
        self.url_entry.insert(0, "https://api.github.com/users/github")
        
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=1, column=0, columnspan=2, pady=10)
        
        self.fetch_button = ttk.Button(button_frame, text="Fetch Data", command=self.fetch_data)
        self.fetch_button.pack(side=tk.LEFT, padx=5)
        
        ttk.Button(button_frame, text="Clear", command=self.clear_output).pack(side=tk.LEFT, padx=5)
        
        self.status_label = ttk.Label(main_frame, text="Ready", foreground="green")
        self.status_label.grid(row=1, column=0, columnspan=2, sticky=tk.W, pady=5)
        
        ttk.Label(main_frame, text="Response:").grid(row=2, column=0, sticky=(tk.W, tk.N), pady=5)
        
        self.output_text = scrolledtext.ScrolledText(main_frame, wrap=tk.WORD, width=80, height=25)
        self.output_text.grid(row=2, column=1, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5, padx=5)
        
    def fetch_data(self):
        url = self.url_entry.get().strip()
        if not url:
            messagebox.showwarning("Input Error", "Please enter a valid URL")
            return
        
        self.fetch_button.config(state=tk.DISABLED)
        self.status_label.config(text="Fetching...", foreground="orange")
        self.output_text.delete(1.0, tk.END)
        
        thread = threading.Thread(target=self._fetch_thread, args=(url,), daemon=True)
        thread.start()
    
    def _fetch_thread(self, url):
        try:
            req = urllib.request.Request(url)
            req.add_header('User-Agent', 'Mozilla/5.0')
            
            with urllib.request.urlopen(req, timeout=10) as response:
                data = response.read().decode('utf-8')
                
                try:
                    json_data = json.loads(data)
                    formatted_data = json.dumps(json_data, indent=2)
                except json.JSONDecodeError:
                    formatted_data = data
                
                self.root.after(0, self._update_success, formatted_data)
        
        except urllib.error.HTTPError as e:
            error_msg = f"HTTP Error {e.code}: {e.reason}"
            self.root.after(0, self._update_error, error_msg)
        except urllib.error.URLError as e:
            error_msg = f"URL Error: {e.reason}"
            self.root.after(0, self._update_error, error_msg)
        except Exception as e:
            error_msg = f"Error: {str(e)}"
            self.root.after(0, self._update_error, error_msg)
    
    def _update_success(self, data):
        self.output_text.insert(1.0, data)
        self.status_label.config(text="Data fetched successfully", foreground="green")
        self.fetch_button.config(state=tk.NORMAL)
    
    def _update_error(self, error_msg):
        self.output_text.insert(1.0, error_msg)
        self.status_label.config(text="Error occurred", foreground="red")
        self.fetch_button.config(state=tk.NORMAL)
    
    def clear_output(self):
        self.output_text.delete(1.0, tk.END)
        self.status_label.config(text="Ready", foreground="green")

if __name__ == "__main__":
    root = tk.Tk()
    app = APIFetcherApp(root)
    root.mainloop()
