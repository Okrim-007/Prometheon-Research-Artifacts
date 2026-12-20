import http.client
import json


def fetch_api_data(host: str, path: str) -> dict:
    """Fetch data from the given API endpoint and return parsed JSON."""
    conn = http.client.HTTPSConnection(host)
    conn.request("GET", path)
    response = conn.getresponse()
    if response.status != 200:
        raise RuntimeError(f"API request failed with status {response.status} {response.reason}")
    data_bytes = response.read()
    conn.close()
    data_str = data_bytes.decode('utf-8')
    return json.loads(data_str)
