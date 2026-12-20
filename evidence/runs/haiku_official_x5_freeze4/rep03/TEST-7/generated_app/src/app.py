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
        while True:
            choice = self.ui.show_main_menu()
            
            if choice == "1":
                self.fetch_and_display()
            elif choice == "2":
                self.manage_sources()
            elif choice == "3":
                print("Exiting...")
                self.db.close()
                break
            else:
                self.ui.display_error("Invalid option")
    
    def fetch_and_display(self):
        sources = self.source_manager.list_sources()
        if not sources:
            self.ui.display_error("No API sources configured")
            return
        
        print("\n=== Available Sources ===")
        for source in sources:
            print(f"{source[0]}. {source[1]}")
        
        try:
            source_id = int(self.ui.prompt_user("Select source ID: "))
        except ValueError:
            self.ui.display_error("Invalid source ID")
            return
        
        source = self.db.get_api_source(source_id)
        if not source:
            self.ui.display_error("Source not found")
            return
        
        source_id, name, url, created_at = source
        data, error = self.api_client.fetch_data(url)
        
        if error:
            self.handle_error(source_id, error)
            self.ui.display_error(error)
        else:
            self.db.add_fetched_data(source_id, str(data))
            formatted = format_api_response(data)
            self.cache_manager.cache_display(source_id, formatted)
            self.ui.display_output(f"Data from {name}", formatted)
    
    def manage_sources(self):
        while True:
            choice = self.ui.show_source_menu()
            
            if choice == "1":
                self.add_source()
            elif choice == "2":
                self.list_sources()
            elif choice == "3":
                self.update_source()
            elif choice == "4":
                self.delete_source()
            elif choice == "5":
                break
            else:
                self.ui.display_error("Invalid option")
    
    def add_source(self):
        name = self.ui.prompt_user("Enter source name: ")
        url = self.ui.prompt_user("Enter API URL: ")
        success, message = self.source_manager.add_source(name, url)
        if success:
            self.ui.display_success(message)
        else:
            self.ui.display_error(message)
    
    def list_sources(self):
        sources = self.source_manager.list_sources()
        if not sources:
            self.ui.display_error("No sources configured")
            return
        
        print("\n=== Configured Sources ===")
        for source in sources:
            print(format_api_source(source[0], source[1], source[2], source[3]))
    
    def update_source(self):
        self.list_sources()
        try:
            source_id = int(self.ui.prompt_user("Enter source ID to update: "))
        except ValueError:
            self.ui.display_error("Invalid source ID")
            return
        
        name = self.ui.prompt_user("Enter new source name: ")
        url = self.ui.prompt_user("Enter new API URL: ")
        success, message = self.source_manager.update_source(source_id, name, url)
        if success:
            self.ui.display_success(message)
        else:
            self.ui.display_error(message)
    
    def delete_source(self):
        self.list_sources()
        try:
            source_id = int(self.ui.prompt_user("Enter source ID to delete: "))
        except ValueError:
            self.ui.display_error("Invalid source ID")
            return
        
        success, message = self.source_manager.delete_source(source_id)
        if success:
            self.ui.display_success(message)
        else:
            self.ui.display_error(message)
    
    def handle_error(self, source_id, error_message):
        self.db.add_fetched_data(source_id, error_message=error_message)
