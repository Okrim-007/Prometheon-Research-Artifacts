import argparse
from crypto_service import encrypt_file, decrypt_file


def main() -> None:
    parser = argparse.ArgumentParser(description='Encrypt or decrypt files using AES-256 CBC mode.')
    subparsers = parser.add_subparsers(dest='command', required=True)

    encrypt_parser = subparsers.add_parser('encrypt', help='Encrypt a file')
    encrypt_parser.add_argument('input', help='Input file path')
    encrypt_parser.add_argument('output', help='Output file path')
    encrypt_parser.add_argument('key', help='Key file path to save the encryption key')

    decrypt_parser = subparsers.add_parser('decrypt', help='Decrypt a file')
    decrypt_parser.add_argument('input', help='Input file path')
    decrypt_parser.add_argument('output', help='Output file path')
    decrypt_parser.add_argument('key', help='Key file path to load the encryption key')

    args = parser.parse_args()

    if args.command == 'encrypt':
        encrypt_file(args.input, args.output, args.key)
    elif args.command == 'decrypt':
        decrypt_file(args.input, args.output, args.key)


if __name__ == '__main__':
    main()
