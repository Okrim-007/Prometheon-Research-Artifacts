from src.crypto import decrypt_data
from src.file_handler import read_encrypted_file, write_file

def decrypt_file(input_path: str, output_path: str, password: str) -> None:
    encrypted = read_encrypted_file(input_path)
    plaintext = decrypt_data(encrypted, password)
    write_file(output_path, plaintext)
