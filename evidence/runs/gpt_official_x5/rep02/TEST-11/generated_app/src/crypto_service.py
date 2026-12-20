from file_io import read_file, write_file
from encryption_key import EncryptionKey, load_key
from aes256_cipher import AES256Cipher


def encrypt_file(input_path: str, output_path: str, key_path: str) -> None:
    key = load_key(key_path)
    data = read_file(input_path)
    cipher = AES256Cipher(key)
    encrypted = cipher.encrypt(data)
    write_file(output_path, encrypted)


def decrypt_file(input_path: str, output_path: str, key_path: str) -> None:
    key = load_key(key_path)
    encrypted_data = read_file(input_path)
    cipher = AES256Cipher(key)
    decrypted = cipher.decrypt(encrypted_data)
    write_file(output_path, decrypted)
