from src.database import Database, APISource, FetchedData
from src.api_client import APIClient
from src.formatter import format_api_response, format_error, format_api_source
from src.source_manager import SourceManager
from src.display_cache import DisplayCacheManager
from src.ui import ConsoleUI

class Application:
    def __init__(self, db):
        self.db = db
        self.ui = ConsoleUI()
        self.source_manager = SourceManager(db)
        self.cache_manager = DisplayCacheManager(db)
        self.api_client = APIClient()
    
    def run(self):
        while True:
            self.ui.show_main_menu()
            choice = self.ui.prompt_user("Enter your choice (1-3)")
            
            if choice == '1':
                self.fetch_and_display()
            elif choice == '2':
                self.manage_sources()
            elif choice == '3':
                print("\nExiting...")
                break
            else:
                self.ui.display_error("Invalid choice. Please try again.")
    
    def fetch_and_display(self):
        success, sources = self.source_manager.list_sources()
        if not success or not sources:
            self.ui.display_error("No sources available. Please add a source first.")
            return
        
        self.ui.display_list(sources, format_api_source)
        source_id_str = self.ui.prompt_user("Enter source ID to fetch")
        
        try:
            source_id = int(source_id_str)
        except ValueError:
            self.ui.display_error("Invalid source ID")
            return
        
        source = APISource.get_by_id(self.db, source_id)
        if not source:
            self.ui.display_error("Source not found")
            return
        
        print(f"\nFetching from {source['name']}...")
        result = self.api_client.fetch_data(source['url'])
        
        if result['success']:
            is_valid, validation_error = self.api_client.validate_response(result['data'])
            if is_valid:
                FetchedData.create(self.db, source_id, response_data=result['data'], status_code=result['status_code'])
                formatted = format_api_response(result['data'], source['name'])
                self.cache_manager.cache_display(source_id, formatted)
                self.ui.display_output(formatted)
                self.ui.display_success("Data fetched and cached successfully")
            else:
                error_msg = validation_error or "Invalid response format"
                FetchedData.create(self.db, source_id, error_message=error_msg, status_code=result['status_code'])
                self.ui.display_error(error_msg)
        else:
            FetchedData.create(self.db, source_id, error_message=result['error'], status_code=result['status_code'])
            formatted = format_error(result['error'], source['name'])
            self.ui.display_output(formatted)
            self.ui.display_error(result['error'])
    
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
        name = self.ui.prompt_user("Enter source name")
        url = self.ui.prompt_user("Enter source URL")
        success, message = self.source_manager.add_source(name, url)
        if success:
            self.ui.display_success(message)
        else:
            self.ui.display_error(message)
    
    def list_sources_interactive(self):
        success, sources = self.source_manager.list_sources()
        if success:
            self.ui.display_list(sources, format_api_source)
        else:
            self.ui.display_error(sources)
    
    def update_source_interactive(self):
        success, sources = self.source_manager.list_sources()
        if not success or not sources:
            self.ui.display_error("No sources available")
            return
        
        self.ui.display_list(sources, format_api_source)
        source_id_str = self.ui.prompt_user("Enter source ID to update")
        
        try:
            source_id = int(source_id_str)
        except ValueError:
            self.ui.display_error("Invalid source ID")
            return
        
        name = self.ui.prompt_user("Enter new source name")
        url = self.ui.prompt_user("Enter new source URL")
        success, message = self.source_manager.update_source(source_id, name, url)
        if success:
            self.ui.display_success(message)
        else:
            self.ui.display_error(message)
    
    def delete_source_interactive(self):
        success, sources = self.source_manager.list_sources()
        if not success or not sources:
            self.ui.display_error("No sources available")
            return
        
        self.ui.display_list(sources, format_api_source)
        source_id_str = self.ui.prompt_user("Enter source ID to delete")
        
        try:
            source_id = int(source_id_str)
        except ValueError:
            self.ui.display_error("Invalid source ID")
            return
        
        success, message = self.source_manager.delete_source(source_id)
        if success:
            self.ui.display_success(message)
        else:
            self.ui.display_error(message)
    
    def handle_error(self, error_message):
        self.ui.display_error(error_message)

def run(db):
    app = Application(db)
    app.run()
