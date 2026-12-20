import requests
from dataclasses import dataclass
from datetime import datetime
from typing import Optional

from src.models import APIData

API_URL = "https://jsonplaceholder.typicode.com/posts/1"


def fetch_api_data() -> Optional[APIData]:
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
        data = response.json()
        # Assuming the API returns JSON with 'id' and 'body' fields
        id_ = data.get('id')
        content = data.get('body') or data.get('content') or str(data)
        timestamp = datetime.utcnow()
        if id_ is None or content is None:
            return None
        return APIData(id=id_, timestamp=timestamp, content=content)
    except (requests.RequestException, ValueError):
        return None
