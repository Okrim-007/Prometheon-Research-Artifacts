import sys
from typing import Optional, List, Dict, Any

class ConsoleUI:
    def __init__(self):
        self.running = True
    
    def show_main_menu(self) -> str:
        print("\n=== API Fetcher ===")
        print("1. Fetch and Display Data")
        print("2. Manage API Sources")
        print("3. Exit")
        return self.prompt_user("Select option (1-3): ")
    
    def show_source_menu(self) -> str:
        print("\n=== Manage API Sources ===")
        print("1. Add Source")
        print("2. List Sources")
        print("3. Update Source")
        print("4. Delete Source")
        print("5. Back to Main Menu")
        return self.prompt_user("Select option (1-5): ")
    
    def prompt_user(self, prompt: str) -> str:
        return input(prompt).strip()
    
    def display_output(self, title: str, content: str):
        print(f"\n=== {title} ===")
        print(content)
    
    def display_error(self, error: str):
        print(f"\n[ERROR] {error}")
    
    def display_success(self, message: str):
        print(f"\n[SUCCESS] {message}")
    
    def display_list(self, items: List[Dict[str, Any]], title: str = "Items"):
        print(f"\n=== {title} ===")
        if not items:
            print("No items found.")
            return
        for item in items:
            print(f"\nID: {item['id']}")
            print(f"Name: {item['name']}")
            print(f"URL: {item['url']}")
    
    def clear_screen(self):
        print("\n" * 2)
