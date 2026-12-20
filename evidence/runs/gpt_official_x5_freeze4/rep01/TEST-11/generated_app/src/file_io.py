def read_file(path: str, mode: str = 'rb') -> bytes | str:
    """Read content from a file.

    Args:
        path: Path to the file.
        mode: Mode to open the file. Default is 'rb' for binary read.

    Returns:
        Content of the file as bytes if mode is binary, else as string.
    """
    with open(path, mode) as f:
        return f.read()


def write_file(path: str, content: bytes | str, mode: str = 'wb') -> None:
    """Write content to a file.

    Args:
        path: Path to the file.
        content: Content to write.
        mode: Mode to open the file. Default is 'wb' for binary write.
    """
    with open(path, mode) as f:
        f.write(content)
