import sys

class ConsoleUI:
    def __init__(self):
        self.running = True
    
    def show_main_menu(self):
        print("\n" + "="*50)
        print("API Data Fetcher - Main Menu")
        print("="*50)
        print("1. Fetch data from a source")
        print("2. Manage API sources")
        print("3. Exit")
        print("="*50)
    
    def show_source_menu(self):
        print("\n" + "="*50)
        print("Manage API Sources")
        print("="*50)
        print("1. Add new source")
        print("2. List all sources")
        print("3. Update source")
        print("4. Delete source")
        print("5. Back to main menu")
        print("="*50)
    
    def prompt_user(self, prompt_text, input_type=str):
        while True:
            try:
                user_input = input(prompt_text).strip()
                if not user_input:
                    print("Input cannot be empty. Please try again.")
                    continue
                if input_type == int:
                    return int(user_input)
                return user_input
            except ValueError:
                print(f"Invalid input. Please enter a valid {input_type.__name__}.")
            except KeyboardInterrupt:
                print("\nOperation cancelled.")
                return None
    
    def display_output(self, output_text):
        print("\n" + "-"*50)
        print(output_text)
        print("-"*50)
    
    def display_error(self, error_text):
        print("\n" + "!"*50)
        print(f"ERROR: {error_text}")
        print("!"*50)
    
    def display_success(self, success_text):
        print("\n" + "*"*50)
        print(f"SUCCESS: {success_text}")
        print("*"*50)
