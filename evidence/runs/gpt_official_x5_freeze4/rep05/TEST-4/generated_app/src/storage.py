from typing import Optional
from src.models import UserInput

_storage: dict[str, UserInput] = {}


def store_text(text: str) -> None:
    """Store the latest user input text."""
    _storage['latest'] = UserInput(text=text)


def get_text() -> Optional[UserInput]:
    """Retrieve the latest stored user input, or None if none stored."""
    return _storage.get('latest')
