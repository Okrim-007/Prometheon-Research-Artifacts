from src.database import Database
from src.api_client import APIClient
from src.formatter import format_api_response, format_error, format_api_source
from src.source_manager import SourceManager
from src.display_cache import DisplayCacheManager
from src.ui import ConsoleUI

class Application:
    def __init__(self, db_path="app.db"):
        self.db = Database(db_path)
        self.api_client = APIClient(timeout=10)
        self.source_manager = SourceManager(self.db)
        self.cache_manager = DisplayCacheManager(self.db)
        self.ui = ConsoleUI()
    
    def run(self):
        while self.ui.running:
            self.ui.show_main_menu()
            choice = self.ui.prompt_user("Enter your choice (1-3): ")
            
            if choice == "1":
                self.fetch_and_display()
            elif choice == "2":
                self.manage_sources()
            elif choice == "3":
                print("\nExiting application. Goodbye!")
                self.ui.running = False
            else:
                self.ui.display_error("Invalid choice. Please try again.")
    
    def fetch_and_display(self):
        success, sources = self.source_manager.list_sources()
        if not success or not sources:
            self.ui.display_error("No API sources configured. Please add one first.")
            return
        
        print("\nAvailable sources:")
        for source in sources:
            source_id, name, url, created_at = source
            print(f"  {source_id}. {name}")
        
        source_id = self.ui.prompt_user("Enter source ID to fetch: ", int)
        if source_id is None:
            return
        
        source = self.db.get_api_source(source_id)
        if not source:
            self.ui.display_error("Source not found.")
            return
        
        source_id, name, url, created_at = source
        print(f"\nFetching data from '{name}'...")
        
        response_data, error_message = self.api_client.fetch_data(url)
        
        if error_message:
            self.handle_error(source_id, error_message)
            return
        
        self.db.add_fetched_data(source_id, response_data=response_data)
        formatted_output = format_api_response(response_data)
        self.cache_manager.cache_display(source_id, formatted_output)
        self.ui.display_output(formatted_output)
    
    def manage_sources(self):
        while True:
            self.ui.show_source_menu()
            choice = self.ui.prompt_user("Enter your choice (1-5): ")
            
            if choice == "1":
                self.add_source_interactive()
            elif choice == "2":
                self.list_sources_interactive()
            elif choice == "3":
                self.update_source_interactive()
            elif choice == "4":
                self.delete_source_interactive()
            elif choice == "5":
                break
            else:
                self.ui.display_error("Invalid choice. Please try again.")
    
    def add_source_interactive(self):
        name = self.ui.prompt_user("Enter source name: ")
        if name is None:
            return
        url = self.ui.prompt_user("Enter source URL (http/https): ")
        if url is None:
            return
        
        success, message = self.source_manager.add_source(name, url)
        if success:
            self.ui.display_success(message)
        else:
            self.ui.display_error(message)
    
    def list_sources_interactive(self):
        success, sources = self.source_manager.list_sources()
        if not success:
            self.ui.display_error(sources)
            return
        
        if not sources:
            self.ui.display_output("No API sources configured yet.")
            return
        
        output = "\nConfigured API Sources:\n"
        for source in sources:
            source_id, name, url, created_at = source
            output += format_api_source(source_id, name, url, created_at) + "\n"
        self.ui.display_output(output)
    
    def update_source_interactive(self):
        success, sources = self.source_manager.list_sources()
        if not success or not sources:
            self.ui.display_error("No sources to update.")
            return
        
        print("\nAvailable sources:")
        for source in sources:
            source_id, name, url, created_at = source
            print(f"  {source_id}. {name}")
        
        source_id = self.ui.prompt_user("Enter source ID to update: ", int)
        if source_id is None:
            return
        
        name = self.ui.prompt_user("Enter new source name: ")
        if name is None:
            return
        url = self.ui.prompt_user("Enter new source URL: ")
        if url is None:
            return
        
        success, message = self.source_manager.update_source(source_id, name, url)
        if success:
            self.ui.display_success(message)
        else:
            self.ui.display_error(message)
    
    def delete_source_interactive(self):
        success, sources = self.source_manager.list_sources()
        if not success or not sources:
            self.ui.display_error("No sources to delete.")
            return
        
        print("\nAvailable sources:")
        for source in sources:
            source_id, name, url, created_at = source
            print(f"  {source_id}. {name}")
        
        source_id = self.ui.prompt_user("Enter source ID to delete: ", int)
        if source_id is None:
            return
        
        confirm = self.ui.prompt_user("Are you sure? (yes/no): ")
        if confirm and confirm.lower() == "yes":
            success, message = self.source_manager.delete_source(source_id)
            if success:
                self.ui.display_success(message)
            else:
                self.ui.display_error(message)
        else:
            print("Deletion cancelled.")
    
    def handle_error(self, source_id, error_message):
        self.db.add_fetched_data(source_id, error_message=error_message)
        formatted_error = format_error(error_message)
        self.ui.display_error(formatted_error)
    
    def close(self):
        self.db.close()
