from src.crypto_operations import derive_key, decrypt_data
from src.file_operations import read_encrypted_file, write_decrypted_file


def decrypt_file(input_path: str, output_path: str, password: str) -> None:
    salt, iv, ciphertext = read_encrypted_file(input_path)
    key = derive_key(password, salt)
    plaintext = decrypt_data(ciphertext, key, iv)
    write_decrypted_file(output_path, plaintext)
