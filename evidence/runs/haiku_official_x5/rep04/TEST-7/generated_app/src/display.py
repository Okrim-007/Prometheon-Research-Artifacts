import sys

def print_header(text):
    print(f'\n{"=" * 60}')
    print(f'{text}')
    print(f'{"=" * 60}')

def print_data(text):
    print(text)

def print_error(text):
    print(f'ERROR: {text}', file=sys.stderr)

def render_output(content):
    print(content)
