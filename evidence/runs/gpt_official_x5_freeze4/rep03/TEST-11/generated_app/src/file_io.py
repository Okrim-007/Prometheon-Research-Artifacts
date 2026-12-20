def read_file(path: str, binary: bool = True) -> bytes | str:
    mode = 'rb' if binary else 'r'
    with open(path, mode) as f:
        return f.read()


def write_file(path: str, content: bytes | str, binary: bool = True) -> None:
    mode = 'wb' if binary else 'w'
    with open(path, mode) as f:
        f.write(content)
