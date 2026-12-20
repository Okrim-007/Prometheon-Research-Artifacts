import time
from datetime import datetime
from src.database import (
    init_database, get_api_sources, insert_api_source,
    insert_fetched_data, insert_display_cache, get_latest_display_cache,
    update_api_source_last_fetched
)
from src.http_client import fetch_api_data
from src.formatter import format_response, validate_response
from src.display import print_header, print_data, print_error, render_output

def configure_api_source(name, url, fetch_interval_seconds=300):
    init_database()
    insert_api_source(name, url, fetch_interval_seconds)
    print_data(f'Configured API source: {name} -> {url}')

def fetch_and_display(api_source_id, api_name, url):
    try:
        response_json = fetch_api_data(url)
        if not validate_response(response_json):
            print_error(f'Invalid JSON from {api_name}')
            return
        
        insert_fetched_data(api_source_id, response_json)
        update_api_source_last_fetched(api_source_id)
        
        formatted = format_response(response_json, api_name)
        insert_display_cache(api_source_id, formatted)
        render_output(formatted)
    except Exception as e:
        print_error(f'Failed to fetch {api_name}: {e}')

def retrieve_and_display_cached(api_source_id, api_name, url, fetch_interval_seconds):
    cache = get_latest_display_cache(api_source_id)
    if cache:
        cached_at = datetime.fromisoformat(cache['cached_at'])
        age_seconds = (datetime.now() - cached_at).total_seconds()
        if age_seconds < fetch_interval_seconds:
            print_data(f'\n(Using cached data for {api_name}, age: {int(age_seconds)}s)')
            render_output(cache['formatted_output'])
            return
    
    fetch_and_display(api_source_id, api_name, url)
