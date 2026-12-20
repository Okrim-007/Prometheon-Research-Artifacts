import requests

API_URL = "https://jsonplaceholder.typicode.com/posts"


def fetch_api_data():
    """Fetch data from the online API and return parsed JSON list."""
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()
    data = response.json()
    # Expecting a list of dicts with keys like 'userId', 'id', 'title', 'body'
    return data
