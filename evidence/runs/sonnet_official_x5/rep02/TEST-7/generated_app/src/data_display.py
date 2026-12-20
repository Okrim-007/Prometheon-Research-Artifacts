"""Formatter and presenter for JSON data to console output."""

import json


class DataDisplay:
    """Console display formatter for JSON data."""
    
    def __init__(self, indent=2):
        """Initialize the display formatter.
        
        Args:
            indent: Number of spaces for JSON indentation (default: 2)
        """
        self.indent = indent
    
    def show(self, data):
        """Display JSON data in human-readable format.
        
        Args:
            data: Python dict, list, or other JSON-serializable data
        """
        if data is None:
            print("No data to display")
            return
        
        try:
            # Format as pretty-printed JSON
            formatted = json.dumps(data, indent=self.indent, ensure_ascii=False)
            print(formatted)
            
            # Show summary
            print()
            print("-" * 60)
            self._show_summary(data)
            
        except (TypeError, ValueError) as e:
            print(f"Error formatting data: {e}")
    
    def _show_summary(self, data):
        """Display a brief summary of the data structure.
        
        Args:
            data: The data to summarize
        """
        if isinstance(data, dict):
            print(f"Type: Object with {len(data)} key(s)")
            if data:
                print(f"Keys: {', '.join(str(k) for k in data.keys())}")
        elif isinstance(data, list):
            print(f"Type: Array with {len(data)} item(s)")
        elif isinstance(data, str):
            print(f"Type: String (length: {len(data)})")
        elif isinstance(data, (int, float)):
            print(f"Type: Number (value: {data})")
        elif isinstance(data, bool):
            print(f"Type: Boolean (value: {data})")
        else:
            print(f"Type: {type(data).__name__}")
