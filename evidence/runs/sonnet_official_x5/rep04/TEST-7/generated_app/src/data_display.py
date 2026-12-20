import json


class DataDisplay:
    """Formatter and display handler for presenting JSON data."""
    
    def __init__(self, indent=2):
        self.indent = indent
    
    def format_json(self, data):
        """Format data as pretty-printed JSON string.
        
        Args:
            data: Python object to format (dict, list, etc.)
            
        Returns:
            Formatted JSON string
        """
        return json.dumps(data, indent=self.indent, ensure_ascii=False)
    
    def display(self, data):
        """Display formatted JSON data to console.
        
        Args:
            data: Python object to display
        """
        formatted = self.format_json(data)
        print(formatted)
    
    def display_error(self, message):
        """Display error message to console.
        
        Args:
            message: Error message string
        """
        print(f"Error: {message}")
