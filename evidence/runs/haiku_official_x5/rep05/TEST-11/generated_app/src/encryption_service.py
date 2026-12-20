import os
from src.crypto import encrypt_data
from src.file_handler import read_file, write_encrypted_file

def encrypt_file(input_path: str, output_path: str, password: str) -> None:
    plaintext = read_file(input_path)
    encrypted = encrypt_data(plaintext, password)
    write_encrypted_file(output_path, encrypted)
