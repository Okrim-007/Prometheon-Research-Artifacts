from src.api_manager import APIManager
from src.fetch_engine import FetchEngine
from src.formatter import Formatter
import sys

class ConsoleUI:
    def __init__(self, db):
        self.db = db
        self.api_manager = APIManager(db)
        self.fetch_engine = FetchEngine(db)
        self.formatter = Formatter()
    
    def main_menu(self):
        while True:
            print("\n" + "="*50)
            print("API Data Fetcher - Main Menu")
            print("="*50)
            print("1. Manage API Sources")
            print("2. Fetch Data")
            print("3. Exit")
            choice = input("Select option: ").strip()
            
            if choice == '1':
                self.source_menu()
            elif choice == '2':
                self.fetch_menu()
            elif choice == '3':
                print("Exiting...")
                break
            else:
                print("Invalid option")
    
    def source_menu(self):
        while True:
            print("\n" + "="*50)
            print("Source Management")
            print("="*50)
            print("1. Add Source")
            print("2. List Sources")
            print("3. Update Source")
            print("4. Delete Source")
            print("5. Back")
            choice = input("Select option: ").strip()
            
            if choice == '1':
                name = input("Source name: ").strip()
                url = input("Source URL: ").strip()
                success, msg = self.api_manager.add_source(name, url)
                print(msg)
            elif choice == '2':
                sources = self.api_manager.list_sources()
                if sources:
                    for src in sources:
                        print(f"ID: {src['id']}, Name: {src['name']}, URL: {src['url']}")
                else:
                    print("No sources found")
            elif choice == '3':
                source_id = input("Source ID: ").strip()
                try:
                    source_id = int(source_id)
                    name = input("New name (leave blank to skip): ").strip() or None
                    url = input("New URL (leave blank to skip): ").strip() or None
                    success, msg = self.api_manager.update_source(source_id, name, url)
                    print(msg)
                except ValueError:
                    print("Invalid ID")
            elif choice == '4':
                source_id = input("Source ID: ").strip()
                try:
                    source_id = int(source_id)
                    success, msg = self.api_manager.delete_source(source_id)
                    print(msg)
                except ValueError:
                    print("Invalid ID")
            elif choice == '5':
                break
            else:
                print("Invalid option")
    
    def fetch_menu(self):
        sources = self.api_manager.list_sources()
        if not sources:
            print("No sources configured")
            return
        
        print("\nAvailable sources:")
        for src in sources:
            print(f"ID: {src['id']}, Name: {src['name']}")
        
        source_id = input("Select source ID: ").strip()
        try:
            source_id = int(source_id)
            success, result = self.fetch_engine.fetch_and_display(source_id)
            source = self.db.get_source(source_id)
            if source:
                output = self.formatter.render_output(source['name'], result if success else "", error=result if not success else None)
                print(output)
        except ValueError:
            print("Invalid ID")
    
    def display_result(self, title, content, error=None):
        output = self.formatter.render_output(title, content, error)
        print(output)
