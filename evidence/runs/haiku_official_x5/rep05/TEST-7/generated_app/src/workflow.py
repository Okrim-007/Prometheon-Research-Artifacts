import time
from src.database import (
    insert_api_source, insert_fetched_data, insert_display_cache,
    get_latest_display_cache, update_api_source_last_fetched
)
from src.http_client import fetch_api_data
from src.data_processor import validate_response, parse_json_response, format_for_display
from src.display import print_fetched_data
from src.config import CACHE_TTL_SECONDS

def fetch_and_display(api_source):
    api_source_id = api_source['id']
    api_source_name = api_source['name']
    url = api_source['url']
    
    response_body, error = fetch_api_data(url)
    if error:
        print(f'Error fetching {api_source_name}: {error}')
        return False
    
    if not validate_response(response_body):
        print(f'Invalid response from {api_source_name}')
        return False
    
    insert_fetched_data(api_source_id, response_body)
    update_api_source_last_fetched(api_source_id)
    
    data, parse_error = parse_json_response(response_body)
    if parse_error:
        print(f'Parse error for {api_source_name}: {parse_error}')
        return False
    
    formatted = format_for_display(data)
    insert_display_cache(api_source_id, formatted)
    print_fetched_data(api_source_name, formatted)
    return True

def configure_api_source(name, url):
    source_id = insert_api_source(name, url)
    if source_id:
        print(f'API source "{name}" configured successfully (ID: {source_id})')
        return True
    else:
        print(f'API source "{name}" already exists')
        return False

def retrieve_cached_display(api_source):
    api_source_id = api_source['id']
    api_source_name = api_source['name']
    
    cache = get_latest_display_cache(api_source_id)
    if not cache:
        print(f'No cached data for {api_source_name}')
        return False
    
    cached_at = cache['cached_at']
    current_time = int(time.time())
    age = current_time - cached_at
    
    if age > CACHE_TTL_SECONDS:
        print(f'Cached data for {api_source_name} expired (age: {age}s)')
        return False
    
    print_fetched_data(api_source_name, cache['formatted_output'])
    return True
