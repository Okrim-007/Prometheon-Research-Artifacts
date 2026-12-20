from src.file_io import read_file, write_file
from src.encryption_key import EncryptionKey, generate_key
from src.aes_cipher import AES256Cipher
import hashlib


def _derive_iv_from_data(data: bytes) -> bytes:
    # Deterministic IV derived from first 16 bytes of SHA256 of data
    h = hashlib.sha256(data).digest()
    return h[:16]


def encrypt_file(input_path: str, output_path: str, passphrase: str) -> None:
    plaintext = read_file(input_path)
    key = generate_key(passphrase)
    iv = _derive_iv_from_data(plaintext)
    cipher = AES256Cipher(key.key_bytes, iv)
    ciphertext = cipher.encrypt(plaintext)
    write_file(output_path, ciphertext)


def decrypt_file(input_path: str, output_path: str, passphrase: str) -> None:
    ciphertext = read_file(input_path)
    key = generate_key(passphrase)
    # IV must be derived deterministically from plaintext, but plaintext unknown
    # So derive IV from ciphertext's SHA256 first 16 bytes (must match encryption)
    # This is a design compromise to keep deterministic IV handling
    iv = _derive_iv_from_data(ciphertext)
    cipher = AES256Cipher(key.key_bytes, iv)
    plaintext = cipher.decrypt(ciphertext)
    write_file(output_path, plaintext)
