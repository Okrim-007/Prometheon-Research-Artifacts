from pathlib import Path

DB_PATH = Path.home() / '.prometheon' / 'api_monitor.db'
HTTP_TIMEOUT_SECONDS = 10
CACHE_TTL_SECONDS = 300
DEFAULT_FETCH_INTERVAL_SECONDS = 60
