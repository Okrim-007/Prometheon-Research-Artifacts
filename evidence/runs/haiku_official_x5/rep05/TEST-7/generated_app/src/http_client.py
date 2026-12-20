import urllib.request
import urllib.error
import json
from src.config import HTTP_TIMEOUT_SECONDS

def validate_url(url):
    return url.startswith('http://') or url.startswith('https://')

def fetch_api_data(url):
    if not validate_url(url):
        return None, 'Invalid URL format'
    try:
        req = urllib.request.Request(url)
        req.add_header('User-Agent', 'Prometheon/1.0')
        with urllib.request.urlopen(req, timeout=HTTP_TIMEOUT_SECONDS) as response:
            data = response.read().decode('utf-8')
            return data, None
    except urllib.error.URLError as e:
        return None, f'URL Error: {str(e)}'
    except urllib.error.HTTPError as e:
        return None, f'HTTP Error {e.code}: {e.reason}'
    except Exception as e:
        return None, f'Error: {str(e)}'
