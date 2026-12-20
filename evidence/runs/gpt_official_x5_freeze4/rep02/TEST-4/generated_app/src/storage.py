stored_text = []

def store_text(text: str) -> None:
    stored_text.append(text)

def get_text() -> list[str]:
    return stored_text.copy()
