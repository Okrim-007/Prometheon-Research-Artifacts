import argparse
import sys
from src.crypto_operations import encrypt_file, decrypt_file
from src.encryption_key import generate_key


def main() -> None:
    parser = argparse.ArgumentParser(description='AES-256 File Encryptor/Decryptor')
    subparsers = parser.add_subparsers(dest='command', required=True)

    genkey_parser = subparsers.add_parser('genkey', help='Generate a new AES-256 key')
    genkey_parser.add_argument('keyfile', help='Path to save the generated key')

    encrypt_parser = subparsers.add_parser('encrypt', help='Encrypt a file')
    encrypt_parser.add_argument('input', help='Input file path')
    encrypt_parser.add_argument('output', help='Output file path')
    encrypt_parser.add_argument('keyfile', help='Key file path')

    decrypt_parser = subparsers.add_parser('decrypt', help='Decrypt a file')
    decrypt_parser.add_argument('input', help='Input file path')
    decrypt_parser.add_argument('output', help='Output file path')
    decrypt_parser.add_argument('keyfile', help='Key file path')

    args = parser.parse_args()

    if args.command == 'genkey':
        key = generate_key()
        with open(args.keyfile, 'wb') as f:
            f.write(key.key_bytes)
        print(f'Key generated and saved to {args.keyfile}')

    elif args.command == 'encrypt':
        try:
            encrypt_file(args.input, args.output, args.keyfile)
            print(f'File encrypted and saved to {args.output}')
        except Exception as e:
            print(f'Encryption failed: {e}', file=sys.stderr)
            sys.exit(1)

    elif args.command == 'decrypt':
        try:
            decrypt_file(args.input, args.output, args.keyfile)
            print(f'File decrypted and saved to {args.output}')
        except Exception as e:
            print(f'Decryption failed: {e}', file=sys.stderr)
            sys.exit(1)
