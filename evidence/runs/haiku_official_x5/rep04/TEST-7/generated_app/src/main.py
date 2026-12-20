import sys
import argparse
from src.database import init_database, get_api_sources
from src.orchestrator import configure_api_source, retrieve_and_display_cached

def main():
    parser = argparse.ArgumentParser(description='Prometheon API Cache Manager')
    subparsers = parser.add_subparsers(dest='command', help='Commands')
    
    config_parser = subparsers.add_parser('config', help='Configure an API source')
    config_parser.add_argument('name', help='API source name')
    config_parser.add_argument('url', help='API endpoint URL')
    config_parser.add_argument('--interval', type=int, default=300, help='Fetch interval in seconds')
    
    fetch_parser = subparsers.add_parser('fetch', help='Fetch and display API data')
    fetch_parser.add_argument('name', help='API source name')
    
    list_parser = subparsers.add_parser('list', help='List configured API sources')
    
    args = parser.parse_args()
    
    if args.command == 'config':
        configure_api_source(args.name, args.url, args.interval)
    elif args.command == 'fetch':
        init_database()
        sources = get_api_sources()
        source = next((s for s in sources if s['name'] == args.name), None)
        if not source:
            print(f'Error: API source "{args.name}" not found', file=sys.stderr)
            sys.exit(1)
        retrieve_and_display_cached(
            source['id'],
            source['name'],
            source['url'],
            source['fetch_interval_seconds']
        )
    elif args.command == 'list':
        init_database()
        sources = get_api_sources()
        if not sources:
            print('No API sources configured')
        else:
            print('\nConfigured API Sources:')
            for source in sources:
                print(f"  {source['name']}: {source['url']} (interval: {source['fetch_interval_seconds']}s)")
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
