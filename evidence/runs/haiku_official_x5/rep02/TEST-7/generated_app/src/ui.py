import sys

class ConsoleUI:
    def __init__(self):
        self.running = True
    
    def show_main_menu(self):
        print("\n=== API Fetcher ===")
        print("1. Fetch data from source")
        print("2. Manage sources")
        print("3. Exit")
        return self.prompt_user("Select option: ")
    
    def show_source_menu(self):
        print("\n=== Manage Sources ===")
        print("1. Add source")
        print("2. List sources")
        print("3. Update source")
        print("4. Delete source")
        print("5. Back to main menu")
        return self.prompt_user("Select option: ")
    
    def prompt_user(self, prompt_text):
        try:
            return input(prompt_text).strip()
        except EOFError:
            return ""
    
    def display_output(self, text):
        print(text)
    
    def display_error(self, error_text):
        print(f"\n[ERROR] {error_text}")
    
    def display_success(self, success_text):
        print(f"\n[SUCCESS] {success_text}")
