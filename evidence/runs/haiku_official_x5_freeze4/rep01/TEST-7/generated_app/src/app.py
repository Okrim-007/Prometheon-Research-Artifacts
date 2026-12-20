from src.database import Database, FetchedData
from src.api_client import APIClient
from src.formatter import format_api_response, format_error, format_fetched_data
from src.source_manager import SourceManager
from src.display_cache import DisplayCacheManager
from src.ui import ConsoleUI
from typing import Optional

class Application:
    def __init__(self, db: Database):
        self.db = db
        self.ui = ConsoleUI()
        self.api_client = APIClient()
        self.source_manager = SourceManager(db)
        self.cache_manager = DisplayCacheManager(db)
    
    def run(self):
        while self.ui.running:
            choice = self.ui.show_main_menu()
            if choice == '1':
                self.fetch_and_display()
            elif choice == '2':
                self.manage_sources()
            elif choice == '3':
                self.ui.running = False
                print("\nGoodbye!")
            else:
                self.ui.display_error("Invalid option")
    
    def fetch_and_display(self):
        sources = self.source_manager.list_sources()
        if not sources:
            self.ui.display_error("No API sources configured")
            return
        
        self.ui.display_list(sources, "Available Sources")
        source_id_str = self.ui.prompt_user("Enter source ID to fetch: ")
        
        try:
            source_id = int(source_id_str)
        except ValueError:
            self.ui.display_error("Invalid source ID")
            return
        
        source = next((s for s in sources if s['id'] == source_id), None)
        if not source:
            self.ui.display_error("Source not found")
            return
        
        self.ui.display_output(f"Fetching from {source['name']}", "Fetching...")
        response_data, error = self.api_client.fetch_data(source['url'])
        
        if error:
            FetchedData.create(self.db, source_id, error_message=error)
            self.ui.display_error(error)
            return
        
        formatted = format_api_response(response_data)
        FetchedData.create(self.db, source_id, response_data=str(response_data))
        self.cache_manager.cache_display(source_id, formatted)
        self.ui.display_output(f"Data from {source['name']}", formatted)
    
    def manage_sources(self):
        while True:
            choice = self.ui.show_source_menu()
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
                self.ui.display_error("Invalid option")
    
    def add_source_interactive(self):
        name = self.ui.prompt_user("Enter source name: ")
        url = self.ui.prompt_user("Enter source URL: ")
        success, message = self.source_manager.add_source(name, url)
        if success:
            self.ui.display_success(message)
        else:
            self.ui.display_error(message)
    
    def list_sources_interactive(self):
        sources = self.source_manager.list_sources()
        self.ui.display_list(sources, "API Sources")
    
    def update_source_interactive(self):
        sources = self.source_manager.list_sources()
        if not sources:
            self.ui.display_error("No sources to update")
            return
        self.ui.display_list(sources, "API Sources")
        source_id_str = self.ui.prompt_user("Enter source ID to update: ")
        try:
            source_id = int(source_id_str)
        except ValueError:
            self.ui.display_error("Invalid source ID")
            return
        name = self.ui.prompt_user("Enter new name: ")
        url = self.ui.prompt_user("Enter new URL: ")
        success, message = self.source_manager.update_source(source_id, name, url)
        if success:
            self.ui.display_success(message)
        else:
            self.ui.display_error(message)
    
    def delete_source_interactive(self):
        sources = self.source_manager.list_sources()
        if not sources:
            self.ui.display_error("No sources to delete")
            return
        self.ui.display_list(sources, "API Sources")
        source_id_str = self.ui.prompt_user("Enter source ID to delete: ")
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
    
    def handle_error(self, error: str):
        self.ui.display_error(error)
