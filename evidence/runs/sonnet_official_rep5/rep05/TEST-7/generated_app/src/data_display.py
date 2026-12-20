import json


class DataDisplay:
    """Formats and presents JSON data for console output."""
    
    @staticmethod
    def format_json(data, indent=2):
        """Format data as pretty-printed JSON string.
        
        Args:
            data: Python object (dict, list, etc.) to format
            indent: Number of spaces for indentation
            
        Returns:
            Formatted JSON string
        """
        return json.dumps(data, indent=indent, ensure_ascii=False)
    
    @staticmethod
    def print_data(data, title=None):
        """Print formatted data to console.
        
        Args:
            data: Python object to display
            title: Optional title to print before data
        """
        if title:
            print(f"\n{title}")
            print("=" * len(title))
        
        print(DataDisplay.format_json(data))
        print()
