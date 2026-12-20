from typing import Any, Dict

class APIData:
    def __init__(self, data_json: str) -> None:
        self.data_json = data_json

    def __repr__(self) -> str:
        return f"APIData(data_json={self.data_json!r})"


class UserSettings:
    def __init__(self, settings: Dict[str, str]) -> None:
        self.settings = settings

    def __repr__(self) -> str:
        return f"UserSettings(settings={self.settings!r})"
