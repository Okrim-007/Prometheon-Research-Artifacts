import requests

API_URL = "https://jsonplaceholder.typicode.com/posts"


def fetch_api_data():
    """Fetch data from the online REST API and return parsed JSON."""
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()
    return response.json()
