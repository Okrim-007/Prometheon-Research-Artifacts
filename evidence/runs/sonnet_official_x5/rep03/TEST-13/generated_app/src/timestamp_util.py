from datetime import datetime


def get_current_timestamp() -> str:
    """Return current timestamp in ISO 8601 format."""
    return datetime.now().isoformat()


def format_timestamp(dt: datetime) -> str:
    """Format datetime object to ISO 8601 string."""
    return dt.isoformat()
