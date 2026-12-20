from file_io import read_file, write_file
from encryption_key import EncryptionKey, load_key, save_key, generate_key
from aes_cipher import encrypt, decrypt, generate_iv


def encrypt_file(input_path: str, output_path: str, key_path: str) -> None:
    key = generate_key()
    save_key(key_path, key)
    plaintext = read_file(input_path)
    iv = generate_iv()
    ciphertext = encrypt(key, plaintext, iv)
    # Store IV + ciphertext
    write_file(output_path, iv + ciphertext)


def decrypt_file(input_path: str, output_path: str, key_path: str) -> None:
    key = load_key(key_path)
    data = read_file(input_path)
    iv = data[:16]
    ciphertext = data[16:]
    plaintext = decrypt(key, ciphertext, iv)
    write_file(output_path, plaintext)
