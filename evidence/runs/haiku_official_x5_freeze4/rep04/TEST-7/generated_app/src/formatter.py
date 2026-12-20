import json
import textwrap

class Formatter:
    def __init__(self, width=80):
        self.width = width
    
    def format_data(self, response_body):
        try:
            data = json.loads(response_body)
            return self._format_object(data, 0)
        except json.JSONDecodeError:
            return response_body
    
    def _format_object(self, obj, indent_level):
        indent = '  ' * indent_level
        next_indent = '  ' * (indent_level + 1)
        
        if isinstance(obj, dict):
            if not obj:
                return '{}'
            lines = ['{']
            for key, value in obj.items():
                formatted_value = self._format_object(value, indent_level + 1)
                lines.append(f"{next_indent}{key}: {formatted_value}")
            lines.append(f"{indent}}}")
            return '\n'.join(lines)
        elif isinstance(obj, list):
            if not obj:
                return '[]'
            lines = ['[']
            for item in obj:
                formatted_item = self._format_object(item, indent_level + 1)
                lines.append(f"{next_indent}{formatted_item}")
            lines.append(f"{indent}]")
            return '\n'.join(lines)
        elif isinstance(obj, str):
            return f'"{obj}"'
        else:
            return str(obj)
    
    def render_output(self, title, content, error=None):
        output = []
        output.append('=' * self.width)
        output.append(title)
        output.append('=' * self.width)
        if error:
            output.append(f"ERROR: {error}")
        else:
            output.append(content)
        output.append('=' * self.width)
        return '\n'.join(output)
