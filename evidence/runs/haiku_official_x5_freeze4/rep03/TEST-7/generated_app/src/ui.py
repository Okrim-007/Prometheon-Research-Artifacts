import sys

class ConsoleUI:
    def __init__(self):
        pass
    
    def show_main_menu(self):
        print("\n=== API Data Fetcher ===")
        print("1. Fetch and Display Data")
        print("2. Manage API Sources")
        print("3. Exit")
        return self.prompt_user("Select option: ")
    
    def show_source_menu(self):
        print("\n=== Manage API Sources ===")
        print("1. Add Source")
        print("2. List Sources")
        print("3. Update Source")
        print("4. Delete Source")
        print("5. Back to Main Menu")
        return self.prompt_user("Select option: ")
    
    def prompt_user(self, message):
        return input(message).strip()
    
    def display_output(self, title, content):
        print(f"\n=== {title} ===")
        print(content)
    
    def display_error(self, error_message):
        print(f"\n[ERROR] {error_message}")
    
    def display_success(self, message):
        print(f"\n[SUCCESS] {message}")
