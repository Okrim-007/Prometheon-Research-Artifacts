import sys
from src.database import init_database, get_api_sources
from src.workflow import fetch_and_display, configure_api_source, retrieve_cached_display
from src.config import DB_PATH

def main():
    init_database()
    
    if len(sys.argv) < 2:
        print('Usage:')
        print('  python main.py add <name> <url>       - Add an API source')
        print('  python main.py fetch <name>           - Fetch and display data')
        print('  python main.py cache <name>           - Display cached data')
        print('  python main.py list                   - List all API sources')
        return
    
    command = sys.argv[1]
    
    if command == 'add':
        if len(sys.argv) < 4:
            print('Usage: python main.py add <name> <url>')
            return
        name = sys.argv[2]
        url = sys.argv[3]
        configure_api_source(name, url)
    
    elif command == 'fetch':
        if len(sys.argv) < 3:
            print('Usage: python main.py fetch <name>')
            return
        name = sys.argv[2]
        sources = get_api_sources()
        source = next((s for s in sources if s['name'] == name), None)
        if source:
            fetch_and_display(source)
        else:
            print(f'API source "{name}" not found')
    
    elif command == 'cache':
        if len(sys.argv) < 3:
            print('Usage: python main.py cache <name>')
            return
        name = sys.argv[2]
        sources = get_api_sources()
        source = next((s for s in sources if s['name'] == name), None)
        if source:
            retrieve_cached_display(source)
        else:
            print(f'API source "{name}" not found')
    
    elif command == 'list':
        sources = get_api_sources()
        if sources:
            print('\n=== Configured API Sources ===')
            for source in sources:
                print(f"  ID: {source['id']}, Name: {source['name']}, URL: {source['url']}")
            print()
        else:
            print('No API sources configured.')
    
    else:
        print(f'Unknown command: {command}')

if __name__ == '__main__':
    main()
