import argparse
from crypto_service import encrypt_file, decrypt_file
from encryption_key import generate_key


def main() -> None:
    parser = argparse.ArgumentParser(description='AES-256 File Encryptor/Decryptor')
    subparsers = parser.add_subparsers(dest='command', required=True)

    # Generate key
    genkey_parser = subparsers.add_parser('genkey', help='Generate a new AES-256 key')
    genkey_parser.add_argument('keyfile', help='Path to save the generated key')

    # Encrypt
    encrypt_parser = subparsers.add_parser('encrypt', help='Encrypt a file')
    encrypt_parser.add_argument('input', help='Input file path')
    encrypt_parser.add_argument('output', help='Output file path')
    encrypt_parser.add_argument('keyfile', help='Key file path')

    # Decrypt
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
        encrypt_file(args.input, args.output, args.keyfile)
        print(f'File encrypted and saved to {args.output}')

    elif args.command == 'decrypt':
        decrypt_file(args.input, args.output, args.keyfile)
        print(f'File decrypted and saved to {args.output}')
