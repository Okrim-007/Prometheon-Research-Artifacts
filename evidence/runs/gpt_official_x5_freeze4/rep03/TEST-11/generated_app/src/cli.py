import sys
import argparse
from src.file_io import read_file, write_file
from src.encryption import EncryptionKey, encrypt_content, decrypt_content


def main() -> None:
    parser = argparse.ArgumentParser(description='AES-256 CBC File Encryptor/Decryptor')
    subparsers = parser.add_subparsers(dest='command', required=True)

    encrypt_parser = subparsers.add_parser('encrypt', help='Encrypt a file')
    encrypt_parser.add_argument('input', help='Input plaintext file path')
    encrypt_parser.add_argument('output', help='Output encrypted file path')
    encrypt_parser.add_argument('password', help='Password for key derivation')

    decrypt_parser = subparsers.add_parser('decrypt', help='Decrypt a file')
    decrypt_parser.add_argument('input', help='Input encrypted file path')
    decrypt_parser.add_argument('output', help='Output decrypted file path')
    decrypt_parser.add_argument('password', help='Password for key derivation')

    args = parser.parse_args()

    # Use a fixed salt for deterministic key derivation (in real apps use random salt stored with ciphertext)
    salt = b'fixed_salt_16b__'

    try:
        key = EncryptionKey.from_password(args.password, salt)

        if args.command == 'encrypt':
            plaintext = read_file(args.input, binary=True)
            encrypted = encrypt_content(key, plaintext)
            write_file(args.output, encrypted, binary=True)
            print(f"File encrypted successfully: {args.output}")

        elif args.command == 'decrypt':
            encrypted = read_file(args.input, binary=True)
            plaintext = decrypt_content(key, encrypted)
            write_file(args.output, plaintext, binary=True)
            print(f"File decrypted successfully: {args.output}")

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
