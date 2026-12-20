import os
import sys
import base64
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2
from cryptography.hazmat.backends import default_backend

def derive_key(password: str, salt: bytes) -> bytes:
    """Derive a Fernet-compatible key from password and salt."""
    kdf = PBKDF2(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
        backend=default_backend()
    )
    key = base64.urlsafe_b64encode(kdf.derive(password.encode()))
    return key

def encrypt_file(input_path: str, output_path: str, password: str) -> None:
    """Encrypt a file using AES-256 via Fernet."""
    if not os.path.exists(input_path):
        print(f"Error: Input file '{input_path}' not found.")
        return
    
    salt = os.urandom(16)
    key = derive_key(password, salt)
    cipher = Fernet(key)
    
    with open(input_path, 'rb') as f:
        plaintext = f.read()
    
    ciphertext = cipher.encrypt(plaintext)
    
    with open(output_path, 'wb') as f:
        f.write(salt + ciphertext)
    
    print(f"File encrypted successfully: {output_path}")

def decrypt_file(input_path: str, output_path: str, password: str) -> None:
    """Decrypt a file using AES-256 via Fernet."""
    if not os.path.exists(input_path):
        print(f"Error: Input file '{input_path}' not found.")
        return
    
    with open(input_path, 'rb') as f:
        data = f.read()
    
    salt = data[:16]
    ciphertext = data[16:]
    
    key = derive_key(password, salt)
    cipher = Fernet(key)
    
    try:
        plaintext = cipher.decrypt(ciphertext)
        with open(output_path, 'wb') as f:
            f.write(plaintext)
        print(f"File decrypted successfully: {output_path}")
    except Exception as e:
        print(f"Error: Decryption failed. Invalid password or corrupted file. {e}")

def main():
    if len(sys.argv) < 4:
        print("Usage: python main.py <encrypt|decrypt> <input_file> <output_file> [password]")
        print("Example: python main.py encrypt secret.txt secret.txt.enc mypassword")
        sys.exit(1)
    
    mode = sys.argv[1].lower()
    input_file = sys.argv[2]
    output_file = sys.argv[3]
    
    if len(sys.argv) >= 5:
        password = sys.argv[4]
    else:
        import getpass
        password = getpass.getpass("Enter password: ")
    
    if mode == 'encrypt':
        encrypt_file(input_file, output_file, password)
    elif mode == 'decrypt':
        decrypt_file(input_file, output_file, password)
    else:
        print(f"Error: Unknown mode '{mode}'. Use 'encrypt' or 'decrypt'.")
        sys.exit(1)

if __name__ == '__main__':
    main()
