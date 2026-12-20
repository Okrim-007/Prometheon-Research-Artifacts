import argparse
from crypto_operations import encrypt_file, decrypt_file
from encryption_key import generate_key, save_key


def main() -> None:
    parser = argparse.ArgumentParser(description='File encryption and decryption tool using AES-256 CBC.')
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
        save_key(args.keyfile, key)
        print(f'Key generated and saved to {args.keyfile}')
    elif args.command == 'encrypt':
        encrypt_file(args.input, args.output, args.keyfile)
        print(f'File encrypted and saved to {args.output}')
    elif args.command == 'decrypt':
        decrypt_file(args.input, args.output, args.keyfile)
        print(f'File decrypted and saved to {args.output}')


if __name__ == '__main__':
    main()
