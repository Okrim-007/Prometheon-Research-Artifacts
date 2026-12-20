import sys
import argparse
from src.file_io import read_file, write_file
from src.encryption import EncryptionKey, encrypt_content, decrypt_content
import hashlib


def derive_key_from_password(password: str) -> EncryptionKey:
    # Derive a 32-byte key from password using SHA-256
    key_bytes = hashlib.sha256(password.encode('utf-8')).digest()
    return EncryptionKey(key=key_bytes)


def main() -> None:
    parser = argparse.ArgumentParser(description='AES-256 File Encryptor/Decryptor')
    subparsers = parser.add_subparsers(dest='command', required=True)

    encrypt_parser = subparsers.add_parser('encrypt', help='Encrypt a file')
    encrypt_parser.add_argument('input', help='Input plaintext file path')
    encrypt_parser.add_argument('output', help='Output encrypted file path')
    encrypt_parser.add_argument('password', help='Password for encryption key derivation')

    decrypt_parser = subparsers.add_parser('decrypt', help='Decrypt a file')
    decrypt_parser.add_argument('input', help='Input encrypted file path')
    decrypt_parser.add_argument('output', help='Output decrypted file path')
    decrypt_parser.add_argument('password', help='Password for decryption key derivation')

    args = parser.parse_args()

    key = derive_key_from_password(args.password)

    if args.command == 'encrypt':
        plaintext = read_file(args.input)
        ciphertext = encrypt_content(key, plaintext)
        write_file(args.output, ciphertext)
        print(f"File encrypted successfully: {args.output}")

    elif args.command == 'decrypt':
        ciphertext = read_file(args.input)
        try:
            plaintext = decrypt_content(key, ciphertext)
        except Exception as e:
            print(f"Decryption failed: {e}")
            sys.exit(1)
        write_file(args.output, plaintext)
        print(f"File decrypted successfully: {args.output}")
