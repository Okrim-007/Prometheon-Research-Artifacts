from file_io import read_file, write_file
from encryption_key import EncryptionKey, load_key
from aes256_cipher import AES256Cipher


def encrypt_file(input_path: str, output_path: str, key_path: str) -> None:
    key = load_key(key_path)
    cipher = AES256Cipher(key)
    plaintext = read_file(input_path)
    ciphertext = cipher.encrypt(plaintext)
    write_file(output_path, ciphertext)


def decrypt_file(input_path: str, output_path: str, key_path: str) -> None:
    key = load_key(key_path)
    cipher = AES256Cipher(key)
    ciphertext = read_file(input_path)
    plaintext = cipher.decrypt(ciphertext)
    write_file(output_path, plaintext)
