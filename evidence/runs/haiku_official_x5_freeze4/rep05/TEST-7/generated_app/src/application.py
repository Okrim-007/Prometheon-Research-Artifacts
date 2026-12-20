from src.database import Database
from src.api_client import APIClient
from src.formatter import format_api_response, format_error, format_api_source
from src.source_manager import SourceManager
from src.display_cache import DisplayCacheManager
from src.ui import ConsoleUI

class Application:
    def __init__(self):
        self.db = Database()
        self.api_client = APIClient()
        self.source_manager = SourceManager(self.db)
        self.cache_manager = DisplayCacheManager(self.db)
        self.ui = ConsoleUI()
    
    def run(self):
        while self.ui.running:
            self.ui.show_main_menu()
            choice = self.ui.prompt_user("Enter your choice (1-3)")
            
            if choice == '1':
                self.fetch_and_display()
            elif choice == '2':
                self.manage_sources()
            elif choice == '3':
                self.ui.display_info("Exiting...")
                self.ui.running = False
            else:
                self.ui.display_error("Invalid choice. Please try again.")
    
    def fetch_and_display(self):
        sources = self.source_manager.list_sources()
        if not sources:
            self.ui.display_error("No API sources configured. Please add one first.")
            return
        
        print("\nAvailable sources:")
        for source in sources:
            print(f"[{source[0]}] {source[1]}")
        
        try:
            source_id = int(self.ui.prompt_user("Enter source ID to fetch"))
            source = self.db.get_api_source(source_id)
            if not source:
                self.ui.display_error("Source not found.")
                return
            
            self.ui.display_info(f"Fetching from {source[1]}...")
            data = self.api_client.fetch_data(source[2])
            self.db.add_fetched_data(source_id, data)
            
            formatted = format_api_response(data, source[1])
            self.cache_manager.cache_display(source_id, formatted)
            self.ui.display_output(formatted)
            self.ui.display_success("Data fetched and cached successfully.")
        except ValueError as e:
            self.handle_error(str(e))
        except Exception as e:
            self.handle_error(str(e))
    
    def manage_sources(self):
        while True:
            self.ui.show_source_menu()
            choice = self.ui.prompt_user("Enter your choice (1-5)")
            
            if choice == '1':
                self.add_source_interactive()
            elif choice == '2':
                self.list_sources_interactive()
            elif choice == '3':
                self.update_source_interactive()
            elif choice == '4':
                self.delete_source_interactive()
            elif choice == '5':
                break
            else:
                self.ui.display_error("Invalid choice. Please try again.")
    
    def add_source_interactive(self):
        try:
            name = self.ui.prompt_user("Enter source name")
            url = self.ui.prompt_user("Enter API URL")
            self.source_manager.add_source(name, url)
            self.ui.display_success(f"Source '{name}' added successfully.")
        except ValueError as e:
            self.handle_error(str(e))
    
    def list_sources_interactive(self):
        sources = self.source_manager.list_sources()
        if not sources:
            self.ui.display_info("No sources configured.")
            return
        
        print("\nConfigured API Sources:")
        print("-" * 50)
        for source in sources:
            print(format_api_source(source[0], source[1], source[2], source[3]))
        print("-" * 50)
    
    def update_source_interactive(self):
        try:
            self.list_sources_interactive()
            source_id = int(self.ui.prompt_user("Enter source ID to update"))
            name = self.ui.prompt_user("Enter new source name")
            url = self.ui.prompt_user("Enter new API URL")
            self.source_manager.update_source(source_id, name, url)
            self.ui.display_success("Source updated successfully.")
        except ValueError as e:
            self.handle_error(str(e))
    
    def delete_source_interactive(self):
        try:
            self.list_sources_interactive()
            source_id = int(self.ui.prompt_user("Enter source ID to delete"))
            self.source_manager.delete_source(source_id)
            self.ui.display_success("Source deleted successfully.")
        except ValueError as e:
            self.handle_error(str(e))
    
    def handle_error(self, error_message):
        self.ui.display_error(error_message)
    
    def cleanup(self):
        self.db.close()
