def read_file_bytes(path: str) -> bytes:
    with open(path, 'rb') as f:
        return f.read()


def write_file_bytes(path: str, data: bytes) -> None:
    with open(path, 'wb') as f:
        f.write(data)
