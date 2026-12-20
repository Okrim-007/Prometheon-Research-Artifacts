import requests

API_URL = "https://api.publicapis.org/entries"


def fetch_api_data():
    """Fetch data from the online API and return parsed JSON."""
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()
    return response.json()
