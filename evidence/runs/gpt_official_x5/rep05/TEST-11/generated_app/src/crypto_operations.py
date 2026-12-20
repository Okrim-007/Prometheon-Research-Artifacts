import os
from src.file_io import read_file, write_file
from src.encryption_key import EncryptionKey, load_key
from src.aes256_cipher import AES256Cipher


def encrypt_file(input_path: str, output_path: str, key_path: str) -> None:
    key = load_key(key_path)
    plaintext = read_file(input_path)
    iv = os.urandom(16)
    cipher = AES256Cipher(key, iv)
    ciphertext = cipher.encrypt(plaintext)
    # Store IV + ciphertext
    write_file(output_path, iv + ciphertext)


def decrypt_file(input_path: str, output_path: str, key_path: str) -> None:
    key = load_key(key_path)
    data = read_file(input_path)
    if len(data) < 16:
        raise ValueError('Input file too short to contain IV')
    iv = data[:16]
    ciphertext = data[16:]
    cipher = AES256Cipher(key, iv)
    plaintext = cipher.decrypt(ciphertext)
    write_file(output_path, plaintext)
