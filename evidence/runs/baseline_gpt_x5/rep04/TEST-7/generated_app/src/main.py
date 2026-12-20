import urllib.request
import json

def fetch_data(url: str) -> dict:
    with urllib.request.urlopen(url) as response:
        if response.status == 200:
            data = response.read()
            return json.loads(data)
        else:
            raise Exception(f"Failed to fetch data: HTTP {response.status}")

def display_data(data: dict) -> None:
    print(json.dumps(data, indent=2))

if __name__ == "__main__":
    # Example API: Public API for random joke
    api_url = "https://official-joke-api.appspot.com/random_joke"
    try:
        data = fetch_data(api_url)
        display_data(data)
    except Exception as e:
        print(f"Error: {e}")
