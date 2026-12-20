import requests


def fetch_api_data(url: str) -> dict:
    """Fetch data from the given REST API URL and return the parsed JSON response."""
    response = requests.get(url)
    response.raise_for_status()
    return response.json()
