import json


class DataDisplay:
    """Formats and displays JSON data in readable console format."""
    
    def __init__(self, indent=2):
        self.indent = indent
    
    def display(self, data, title=None):
        """Display JSON data with optional title.
        
        Args:
            data: Dict, list, or JSON-serializable object
            title: Optional title string to display before data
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
    
    def display_success(self, message):
        """Display success message.
        
        Args:
            message: Success message string
        """
        print(f"\n[SUCCESS] {message}")
