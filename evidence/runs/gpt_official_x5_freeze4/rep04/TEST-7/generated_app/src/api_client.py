import urllib.request
import json
from typing import Any

def fetch_api_data(api_url: str) -> Any:
    with urllib.request.urlopen(api_url) as response:
        if response.status != 200:
            raise RuntimeError(f"API request failed with status {response.status}")
        data = response.read()
        return json.loads(data)
