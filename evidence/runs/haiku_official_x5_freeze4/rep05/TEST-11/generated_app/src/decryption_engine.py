from src.crypto import derive_key, decrypt_data
from src.file_handler import read_encrypted_file, write_decrypted_file

def decrypt_file(input_path: str, output_path: str, password: str) -> None:
    """Orchestrate decryption: read file, derive key, decrypt with tag verification, write plaintext."""
    password_bytes = password.encode('utf-8')
    salt, nonce, ciphertext = read_encrypted_file(input_path)
    
    key = derive_key(password_bytes, salt)
    plaintext = decrypt_data(ciphertext, key, nonce)
    
    write_decrypted_file(output_path, plaintext)
