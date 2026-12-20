import sys

class ConsoleUI:
    @staticmethod
    def show_main_menu():
        print("\n" + "="*50)
        print("Prometheon API Fetch Application")
        print("="*50)
        print("1. Fetch and Display Data")
        print("2. Manage API Sources")
        print("3. Exit")
        print("="*50)
    
    @staticmethod
    def show_source_menu():
        print("\n" + "="*50)
        print("Manage API Sources")
        print("="*50)
        print("1. Add Source")
        print("2. List Sources")
        print("3. Update Source")
        print("4. Delete Source")
        print("5. Back to Main Menu")
        print("="*50)
    
    @staticmethod
    def prompt_user(prompt_text):
        return input(f"\n{prompt_text}: ").strip()
    
    @staticmethod
    def display_output(output):
        print(output)
    
    @staticmethod
    def display_error(error_message):
        print(f"\n[ERROR] {error_message}")
    
    @staticmethod
    def display_success(message):
        print(f"\n[SUCCESS] {message}")
    
    @staticmethod
    def display_list(items, formatter=None):
        if not items:
            print("\nNo items found.")
            return
        print("\n" + "-"*50)
        for item in items:
            if formatter:
                print(formatter(item))
            else:
                print(item)
        print("-"*50)

def show_main_menu():
    ConsoleUI.show_main_menu()

def show_source_menu():
    ConsoleUI.show_source_menu()

def prompt_user(prompt_text):
    return ConsoleUI.prompt_user(prompt_text)

def display_output(output):
    ConsoleUI.display_output(output)
