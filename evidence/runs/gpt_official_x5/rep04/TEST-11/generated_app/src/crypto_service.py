import os
from typing import Optional
from file_handler import load_file_content, write_file_content
from encryption_key import EncryptionKey, generate_key, load_key
from aes256_cipher import AES256Cipher


def encrypt_file(input_path: str, output_path: str, key: EncryptionKey) -> None:
    plaintext = load_file_content(input_path)
    iv = os.urandom(16)  # 16 bytes IV for CBC
    cipher = AES256Cipher(key.key_bytes, mode='CBC', iv=iv)
    ciphertext = cipher.encrypt(plaintext)
    # Store IV + ciphertext
    write_file_content(output_path, iv + ciphertext)


def decrypt_file(input_path: str, output_path: str, key: EncryptionKey) -> None:
    data = load_file_content(input_path)
    if len(data) < 16:
        raise ValueError('Input data too short to contain IV')
    iv = data[:16]
    ciphertext = data[16:]
    cipher = AES256Cipher(key.key_bytes, mode='CBC', iv=iv)
    plaintext = cipher.decrypt(ciphertext)
    write_file_content(output_path, plaintext)
