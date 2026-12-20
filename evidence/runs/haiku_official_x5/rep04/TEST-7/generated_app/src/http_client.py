import urllib.request
import urllib.error
import json
import time

def validate_url(url):
    return url.startswith('http://') or url.startswith('https://')

def fetch_api_data(url):
    if not validate_url(url):
        raise ValueError(f'Invalid URL: {url}')
    
    try:
        req = urllib.request.Request(url)
        req.add_header('User-Agent', 'Prometheon/1.0')
        with urllib.request.urlopen(req, timeout=10) as response:
            data = response.read().decode('utf-8')
            json.loads(data)
            return data
    except urllib.error.URLError as e:
        raise RuntimeError(f'URL error fetching {url}: {e}')
    except urllib.error.HTTPError as e:
        raise RuntimeError(f'HTTP error {e.code} fetching {url}')
    except json.JSONDecodeError as e:
        raise ValueError(f'Invalid JSON response from {url}: {e}')
    except Exception as e:
        raise RuntimeError(f'Error fetching {url}: {e}')
