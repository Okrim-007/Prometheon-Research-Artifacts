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
            print(f"{'=' * 60}")
        
        formatted = json.dumps(data, indent=self.indent, ensure_ascii=False)
        print(formatted)
    
    def display_error(self, error_message):
        """Display error message in formatted style.
        
        Args:
            error_message: Error message string
        """
        print(f"\n{'!' * 60}")
        print(f"ERROR: {error_message}")
        print(f"{'!' * 60}\n")
    
    def display_summary(self, data):
        """Display summary information about the data.
        
        Args:
            data: JSON data to summarize
        """
        if isinstance(data, dict):
            print(f"\nData type: Dictionary with {len(data)} keys")
            if data:
                print(f"Keys: {', '.join(list(data.keys())[:10])}")
        elif isinstance(data, list):
            print(f"\nData type: List with {len(data)} items")
            if data and isinstance(data[0], dict):
                print(f"First item keys: {', '.join(list(data[0].keys())[:10])}")
        else:
            print(f"\nData type: {type(data).__name__}")
