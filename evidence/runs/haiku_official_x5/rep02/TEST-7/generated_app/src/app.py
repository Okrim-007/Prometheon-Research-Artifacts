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
            choice = self.ui.show_main_menu()
            if choice == '1':
                self.fetch_and_display()
            elif choice == '2':
                self.manage_sources()
            elif choice == '3':
                self.ui.running = False
                self.db.close()
                print("Goodbye!")
            else:
                self.ui.display_error("Invalid option")
    
    def fetch_and_display(self):
        result = self.source_manager.list_sources()
        if not result['success']:
            self.ui.display_error(result['error'])
            return
        
        sources = result['sources']
        if not sources:
            self.ui.display_error("No sources configured")
            return
        
        print("\n=== Available Sources ===")
        for source in sources:
            print(format_api_source(source))
        
        source_id_str = self.ui.prompt_user("Enter source ID to fetch: ")
        try:
            source_id = int(source_id_str)
        except ValueError:
            self.ui.display_error("Invalid source ID")
            return
        
        source = self.db.get_api_source(source_id)
        if not source:
            self.ui.display_error("Source not found")
            return
        
        response = self.api_client.fetch_data(source['url'])
        if 'error' in response:
            self.handle_error(source_id, source['name'], response['error'])
        else:
            response_json = str(response['data'])
            self.db.add_fetched_data(source_id, response_json)
            formatted = format_api_response(response_json, source['name'])
            self.cache_manager.cache_display(source_id, formatted)
            self.ui.display_output(formatted)
            self.ui.display_success(f"Data fetched from {source['name']}")
    
    def manage_sources(self):
        while True:
            choice = self.ui.show_source_menu()
            if choice == '1':
                self.add_source()
            elif choice == '2':
                self.list_sources()
            elif choice == '3':
                self.update_source()
            elif choice == '4':
                self.delete_source()
            elif choice == '5':
                break
            else:
                self.ui.display_error("Invalid option")
    
    def add_source(self):
        name = self.ui.prompt_user("Enter source name: ")
        url = self.ui.prompt_user("Enter source URL: ")
        result = self.source_manager.add_source(name, url)
        if result['success']:
            self.ui.display_success(f"Source added with ID {result['source_id']}")
        else:
            self.ui.display_error(result['error'])
    
    def list_sources(self):
        result = self.source_manager.list_sources()
        if result['success']:
            if result['sources']:
                print("\n=== Configured Sources ===")
                for source in result['sources']:
                    print(format_api_source(source))
            else:
                print("\nNo sources configured")
        else:
            self.ui.display_error(result['error'])
    
    def update_source(self):
        self.list_sources()
        source_id_str = self.ui.prompt_user("Enter source ID to update: ")
        try:
            source_id = int(source_id_str)
        except ValueError:
            self.ui.display_error("Invalid source ID")
            return
        
        name = self.ui.prompt_user("Enter new name (leave blank to skip): ")
        url = self.ui.prompt_user("Enter new URL (leave blank to skip): ")
        result = self.source_manager.update_source(source_id, name if name else None, url if url else None)
        if result['success']:
            self.ui.display_success("Source updated")
        else:
            self.ui.display_error(result['error'])
    
    def delete_source(self):
        self.list_sources()
        source_id_str = self.ui.prompt_user("Enter source ID to delete: ")
        try:
            source_id = int(source_id_str)
        except ValueError:
            self.ui.display_error("Invalid source ID")
            return
        
        confirm = self.ui.prompt_user("Are you sure? (yes/no): ")
        if confirm.lower() == 'yes':
            result = self.source_manager.delete_source(source_id)
            if result['success']:
                self.ui.display_success("Source deleted")
            else:
                self.ui.display_error(result['error'])
    
    def handle_error(self, source_id, source_name, error_message):
        self.db.add_fetched_data(source_id, error_message=error_message)
        formatted = format_error(error_message, source_name)
        self.cache_manager.cache_display(source_id, formatted)
        self.ui.display_output(formatted)
        self.ui.display_error(f"Failed to fetch from {source_name}")
