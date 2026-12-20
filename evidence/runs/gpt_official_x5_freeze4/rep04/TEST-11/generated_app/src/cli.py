import sys
import os
import argparse
from src.file_io import load_file, save_file
from src.encryption_key import EncryptionKey, generate_key
from src.crypto_engine import encrypt_data, decrypt_data
from src.crypto_config import CipherConfig
from src.file_data import FileData


def main() -> None:
    parser = argparse.ArgumentParser(description='Encrypt or decrypt files using AES-256-CBC.')
    subparsers = parser.add_subparsers(dest='command', required=True)

    encrypt_parser = subparsers.add_parser('encrypt', help='Encrypt a file')
    encrypt_parser.add_argument('input', help='Input file path')
    encrypt_parser.add_argument('output', help='Output file path')
    encrypt_parser.add_argument('--keyfile', help='Path to key file (will generate if missing)')

    decrypt_parser = subparsers.add_parser('decrypt', help='Decrypt a file')
    decrypt_parser.add_argument('input', help='Input file path')
    decrypt_parser.add_argument('output', help='Output file path')
    decrypt_parser.add_argument('keyfile', help='Path to key file')
    decrypt_parser.add_argument('ivfile', help='Path to IV file')

    args = parser.parse_args()

    if args.command == 'encrypt':
        # Load input file
        plaintext = load_file(args.input)

        # Load or generate key
        if args.keyfile and os.path.exists(args.keyfile):
            key_bytes = load_file(args.keyfile)
            key = EncryptionKey(key_bytes=key_bytes)
        else:
            key = generate_key()
            if args.keyfile:
                save_file(args.keyfile, key.key_bytes)

        # Generate random IV
        from os import urandom
        iv = urandom(16)

        config = CipherConfig(algorithm='AES', mode='CBC', iv=iv)

        ciphertext = encrypt_data(key, config, plaintext)

        # Save ciphertext
        save_file(args.output, ciphertext)

        # Save IV to a file alongside ciphertext
        iv_path = args.output + '.iv'
        save_file(iv_path, iv)

        print(f'Encryption complete. Ciphertext saved to {args.output}')
        print(f'IV saved to {iv_path}')
        if args.keyfile:
            print(f'Key saved to {args.keyfile}')

    elif args.command == 'decrypt':
        ciphertext = load_file(args.input)
        key_bytes = load_file(args.keyfile)
        iv = load_file(args.ivfile)

        key = EncryptionKey(key_bytes=key_bytes)
        config = CipherConfig(algorithm='AES', mode='CBC', iv=iv)

        plaintext = decrypt_data(key, config, ciphertext)

        save_file(args.output, plaintext)

        print(f'Decryption complete. Plaintext saved to {args.output}')

if __name__ == '__main__':
    main()
