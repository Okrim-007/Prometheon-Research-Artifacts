import sys

class ConsoleUI:
    def __init__(self):
        self.running = True
    
    def show_main_menu(self):
        print("\n" + "=" * 50)
        print("API Data Fetcher - Main Menu")
        print("=" * 50)
        print("1. Fetch data from API source")
        print("2. Manage API sources")
        print("3. Exit")
        print("=" * 50)
    
    def show_source_menu(self):
        print("\n" + "=" * 50)
        print("Manage API Sources")
        print("=" * 50)
        print("1. Add new source")
        print("2. List sources")
        print("3. Update source")
        print("4. Delete source")
        print("5. Back to main menu")
        print("=" * 50)
    
    def prompt_user(self, prompt_text):
        return input(f"\n{prompt_text}: ").strip()
    
    def display_output(self, output):
        print(output)
    
    def display_error(self, error_message):
        print(f"\n[ERROR] {error_message}")
    
    def display_success(self, message):
        print(f"\n[SUCCESS] {message}")
    
    def display_info(self, message):
        print(f"\n[INFO] {message}")
