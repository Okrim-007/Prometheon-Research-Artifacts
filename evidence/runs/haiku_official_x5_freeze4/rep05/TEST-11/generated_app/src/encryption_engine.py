import os
from src.crypto import derive_key, encrypt_data
from src.file_handler import read_plaintext_file, write_encrypted_file

def encrypt_file(input_path: str, output_path: str, password: str) -> None:
    """Orchestrate encryption: derive key, read file, encrypt, write artifact."""
    password_bytes = password.encode('utf-8')
    salt = os.urandom(16)
    nonce = os.urandom(12)
    
    key = derive_key(password_bytes, salt)
    plaintext = read_plaintext_file(input_path)
    ciphertext = encrypt_data(plaintext, key, nonce)
    
    write_encrypted_file(output_path, salt, nonce, ciphertext)
