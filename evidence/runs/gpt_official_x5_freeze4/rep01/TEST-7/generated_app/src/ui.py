from typing import Any


def display_data(data: Any) -> None:
    """Display the given data to the user via command-line."""
    import json
    print(json.dumps(data, indent=2, ensure_ascii=False))
