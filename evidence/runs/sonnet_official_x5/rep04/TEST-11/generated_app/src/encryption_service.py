from src.crypto_operations import generate_salt, generate_iv, derive_key, encrypt_data
from src.file_operations import read_file, write_encrypted_file


def encrypt_file(input_path: str, output_path: str, password: str):
    plaintext = read_file(input_path)
    salt = generate_salt()
    iv = generate_iv()
    key = derive_key(password, salt)
    ciphertext = encrypt_data(plaintext, key, iv)
    write_encrypted_file(output_path, salt, iv, ciphertext)
