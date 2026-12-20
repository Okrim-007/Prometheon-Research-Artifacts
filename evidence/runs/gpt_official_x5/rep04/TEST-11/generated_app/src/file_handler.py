def load_file_content(path: str) -> bytes:
    with open(path, 'rb') as f:
        return f.read()


def write_file_content(path: str, data: bytes) -> None:
    with open(path, 'wb') as f:
        f.write(data)
