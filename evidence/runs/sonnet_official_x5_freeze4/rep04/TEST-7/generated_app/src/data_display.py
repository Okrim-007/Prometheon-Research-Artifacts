import json
import sys


class DataDisplay:
    """Formats and displays JSON data to console output stream."""
    
    def __init__(self, output_stream=None):
        self.output_stream = output_stream or sys.stdout
    
    def display(self, data, indent=2):
        """Display data as formatted JSON to the output stream.
        
        Args:
            data: Python object to display (dict, list, etc.)
            indent: Number of spaces for JSON indentation
        """
        formatted = json.dumps(data, indent=indent, ensure_ascii=False)
        self.output_stream.write(formatted)
        self.output_stream.write('\n')
        self.output_stream.flush()
    
    def display_error(self, message):
        """Display an error message to the output stream.
        
        Args:
            message: Error message string to display
        """
        self.output_stream.write(f"Error: {message}\n")
        self.output_stream.flush()
