from dataclasses import dataclass
from typing import Optional

@dataclass
class UserInput:
    text: str

_storage: list[UserInput] = []

def store_user_input(text: str) -> None:
    user_input = UserInput(text=text)
    _storage.append(user_input)

def get_last_user_input() -> Optional[UserInput]:
    if _storage:
        return _storage[-1]
    return None
