import argparse
from src.crypto_service import encrypt_file, decrypt_file


def main() -> None:
    parser = argparse.ArgumentParser(description='AES-256 CBC File Encryptor/Decryptor')
    subparsers = parser.add_subparsers(dest='command', required=True)

    encrypt_parser = subparsers.add_parser('encrypt', help='Encrypt a file')
    encrypt_parser.add_argument('input', help='Input file path')
    encrypt_parser.add_argument('output', help='Output file path')
    encrypt_parser.add_argument('passphrase', help='Passphrase for key generation')

    decrypt_parser = subparsers.add_parser('decrypt', help='Decrypt a file')
    decrypt_parser.add_argument('input', help='Input file path')
    decrypt_parser.add_argument('output', help='Output file path')
    decrypt_parser.add_argument('passphrase', help='Passphrase for key generation')

    args = parser.parse_args()

    if args.command == 'encrypt':
        encrypt_file(args.input, args.output, args.passphrase)
        print(f'File encrypted and saved to {args.output}')
    elif args.command == 'decrypt':
        decrypt_file(args.input, args.output, args.passphrase)
        print(f'File decrypted and saved to {args.output}')


if __name__ == '__main__':
    main()
