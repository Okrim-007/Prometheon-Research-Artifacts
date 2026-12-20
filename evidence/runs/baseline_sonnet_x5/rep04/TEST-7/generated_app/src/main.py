import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import urllib.request
import json
import threading

class APIViewerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("API Data Viewer")
        self.root.geometry("800x600")
        
        # URL input frame
        input_frame = ttk.Frame(root, padding="10")
        input_frame.pack(fill=tk.X)
        
        ttk.Label(input_frame, text="API URL:").pack(side=tk.LEFT, padx=5)
        
        self.url_var = tk.StringVar(value="https://api.github.com/users/github")
        self.url_entry = ttk.Entry(input_frame, textvariable=self.url_var, width=60)
        self.url_entry.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        self.fetch_btn = ttk.Button(input_frame, text="Fetch Data", command=self.fetch_data)
        self.fetch_btn.pack(side=tk.LEFT, padx=5)
        
        # Status label
        self.status_var = tk.StringVar(value="Ready")
        status_label = ttk.Label(root, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_label.pack(fill=tk.X, padx=10, pady=5)
        
        # Data display area
        display_frame = ttk.Frame(root, padding="10")
        display_frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(display_frame, text="Response Data:").pack(anchor=tk.W)
        
        self.data_text = scrolledtext.ScrolledText(display_frame, wrap=tk.WORD, width=80, height=25)
        self.data_text.pack(fill=tk.BOTH, expand=True, pady=5)
        
        # Example URLs frame
        examples_frame = ttk.LabelFrame(root, text="Example APIs", padding="10")
        examples_frame.pack(fill=tk.X, padx=10, pady=5)
        
        examples = [
            ("GitHub User", "https://api.github.com/users/github"),
            ("Random User", "https://randomuser.me/api/"),
            ("JSON Placeholder", "https://jsonplaceholder.typicode.com/posts/1"),
            ("Cat Facts", "https://catfact.ninja/fact")
        ]
        
        for i, (name, url) in enumerate(examples):
            btn = ttk.Button(examples_frame, text=name, 
                           command=lambda u=url: self.load_example(u))
            btn.grid(row=0, column=i, padx=5)
    
    def load_example(self, url):
        self.url_var.set(url)
        self.fetch_data()
    
    def fetch_data(self):
        url = self.url_var.get().strip()
        if not url:
            messagebox.showwarning("Input Error", "Please enter a URL")
            return
        
        self.fetch_btn.config(state=tk.DISABLED)
        self.status_var.set("Fetching data...")
        self.data_text.delete(1.0, tk.END)
        
        thread = threading.Thread(target=self._fetch_thread, args=(url,), daemon=True)
        thread.start()
    
    def _fetch_thread(self, url):
        try:
            req = urllib.request.Request(url)
            req.add_header('User-Agent', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')
            
            with urllib.request.urlopen(req, timeout=10) as response:
                data = response.read().decode('utf-8')
                
                try:
                    json_data = json.loads(data)
                    formatted_data = json.dumps(json_data, indent=2, ensure_ascii=False)
                except json.JSONDecodeError:
                    formatted_data = data
                
                self.root.after(0, self._update_display, formatted_data, True)
        
        except urllib.error.HTTPError as e:
            error_msg = f"HTTP Error {e.code}: {e.reason}\n\nURL: {url}"
            self.root.after(0, self._update_display, error_msg, False)
        
        except urllib.error.URLError as e:
            error_msg = f"URL Error: {e.reason}\n\nURL: {url}"
            self.root.after(0, self._update_display, error_msg, False)
        
        except Exception as e:
            error_msg = f"Error: {str(e)}\n\nURL: {url}"
            self.root.after(0, self._update_display, error_msg, False)
    
    def _update_display(self, data, success):
        self.data_text.delete(1.0, tk.END)
        self.data_text.insert(1.0, data)
        
        if success:
            self.status_var.set(f"Data fetched successfully ({len(data)} characters)")
        else:
            self.status_var.set("Error fetching data")
        
        self.fetch_btn.config(state=tk.NORMAL)

def main():
    root = tk.Tk()
    app = APIViewerApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
