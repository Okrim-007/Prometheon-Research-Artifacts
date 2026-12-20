stored_text = ""

def store_text(text: str) -> None:
    global stored_text
    stored_text = text


def get_text() -> str:
    return stored_text
