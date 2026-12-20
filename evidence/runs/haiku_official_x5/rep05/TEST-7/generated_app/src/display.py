import sys

def render_display(content):
    print(content)

def print_api_sources(sources):
    if not sources:
        print('No API sources configured.')
        return
    print('\n=== Configured API Sources ===')
    for source in sources:
        print(f"  ID: {source['id']}, Name: {source['name']}, URL: {source['url']}")
        if source['last_fetched']:
            print(f"    Last Fetched: {source['last_fetched']}")
    print()

def print_fetched_data(api_source_name, formatted_output):
    print(f'\n=== Data from {api_source_name} ===')
    print(formatted_output)
    print()
