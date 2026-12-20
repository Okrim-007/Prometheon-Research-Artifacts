import json


class DataDisplay:
    """Formats and displays JSON data in readable console format."""
    
    @staticmethod
    def print_json(data, indent=2):
        """Print JSON data with pretty formatting.
        
        Args:
            data: JSON-serializable data (dict, list, etc.)
            indent: Number of spaces for indentation
        """
        formatted = json.dumps(data, indent=indent, ensure_ascii=False)
        print(formatted)
    
    @staticmethod
    def print_summary(data):
        """Print a summary of the data structure.
        
        Args:
            data: JSON data to summarize
        """
        if isinstance(data, dict):
            print(f"Dictionary with {len(data)} keys: {list(data.keys())}")
        elif isinstance(data, list):
            print(f"List with {len(data)} items")
            if data and isinstance(data[0], dict):
                print(f"First item keys: {list(data[0].keys())}")
        else:
            print(f"Data type: {type(data).__name__}")
