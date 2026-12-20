import os
import sys
import hashlib
import secrets
from pathlib import Path
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding


def derive_key(password: str, salt: bytes) -> bytes:
    """Derive a 256-bit key from password using PBKDF2."""
    return hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000, dklen=32)


def encrypt_file(input_path: str, output_path: str, password: str) -> None:
    """Encrypt a file using AES-256-CBC."""
    salt = secrets.token_bytes(16)
    iv = secrets.token_bytes(16)
    key = derive_key(password, salt)
    
    with open(input_path, 'rb') as f:
        plaintext = f.read()
    
    padder = padding.PKCS7(128).padder()
    padded_data = padder.update(plaintext) + padder.finalize()
    
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(padded_data) + encryptor.finalize()
    
    with open(output_path, 'wb') as f:
        f.write(salt)
        f.write(iv)
        f.write(ciphertext)
    
    print(f"File encrypted successfully: {output_path}")


def decrypt_file(input_path: str, output_path: str, password: str) -> None:
    """Decrypt a file using AES-256-CBC."""
    with open(input_path, 'rb') as f:
        salt = f.read(16)
        iv = f.read(16)
        ciphertext = f.read()
    
    key = derive_key(password, salt)
    
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    decryptor = cipher.decryptor()
    padded_plaintext = decryptor.update(ciphertext) + decryptor.finalize()
    
    unpadder = padding.PKCS7(128).unpadder()
    plaintext = unpadder.update(padded_plaintext) + unpadder.finalize()
    
    with open(output_path, 'wb') as f:
        f.write(plaintext)
    
    print(f"File decrypted successfully: {output_path}")


def main():
    if len(sys.argv) < 5:
        print("Usage:")
        print("  Encrypt: python main.py encrypt <input_file> <output_file> <password>")
        print("  Decrypt: python main.py decrypt <input_file> <output_file> <password>")
        sys.exit(1)
    
    operation = sys.argv[1].lower()
    input_file = sys.argv[2]
    output_file = sys.argv[3]
    password = sys.argv[4]
    
    if not os.path.exists(input_file):
        print(f"Error: Input file '{input_file}' does not exist.")
        sys.exit(1)
    
    try:
        if operation == 'encrypt':
            encrypt_file(input_file, output_file, password)
        elif operation == 'decrypt':
            decrypt_file(input_file, output_file, password)
        else:
            print(f"Error: Unknown operation '{operation}'. Use 'encrypt' or 'decrypt'.")
            sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
