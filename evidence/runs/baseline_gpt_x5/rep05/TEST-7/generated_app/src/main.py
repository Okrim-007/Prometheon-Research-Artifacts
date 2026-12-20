import urllib.request
import json

def fetch_data(url: str) -> dict:
    with urllib.request.urlopen(url) as response:
        if response.status == 200:
            data = response.read()
            return json.loads(data)
        else:
            raise Exception(f"Failed to fetch data, status code: {response.status}")

def display_data(data: dict) -> None:
    print("Fetched Data:")
    print(json.dumps(data, indent=2))

def main() -> None:
    url = "https://api.github.com/repos/python/cpython"
    try:
        data = fetch_data(url)
        display_data(data)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
