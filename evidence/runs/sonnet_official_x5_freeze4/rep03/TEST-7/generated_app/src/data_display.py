import json


class DataDisplay:
    """Formats and displays JSON data in readable console format."""
    
    def __init__(self, indent=2):
        self.indent = indent
    
    def display(self, data, title=None):
        """Display JSON data with optional title.
        
        Args:
            data: JSON-serializable data (dict, list, etc.)
            title: Optional title to display before data
        """
        if title:
            print(f"\n{'=' * 60}")
            print(f"{title}")
            print('=' * 60)
        
        formatted = json.dumps(data, indent=self.indent, ensure_ascii=False)
        print(formatted)
    
    def display_error(self, error_message):
        """Display error message in formatted style.
        
        Args:
            error_message: Error message string
        """
        print(f"\n[ERROR] {error_message}")
    
    def display_info(self, info_message):
        """Display informational message.
        
        Args:
            info_message: Info message string
        """
        print(f"\n[INFO] {info_message}")
