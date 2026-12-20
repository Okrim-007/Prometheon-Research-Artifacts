import sys
import argparse
from file_io import read_file, write_file
from encryption_key import generate_key, load_key, EncryptionKey
from aes256_cipher import encrypt, decrypt


def main() -> None:
    parser = argparse.ArgumentParser(description="AES-256 CBC mode file encryptor/decryptor")
    subparsers = parser.add_subparsers(dest='command', required=True)

    # Encrypt command
    encrypt_parser = subparsers.add_parser('encrypt', help='Encrypt a file')
    encrypt_parser.add_argument('input', help='Input file path')
    encrypt_parser.add_argument('output', help='Output file path')
    encrypt_parser.add_argument('--keyfile', help='Path to key file (if omitted, a new key is generated and saved to keyfile)')
    encrypt_parser.add_argument('--savekey', help='Path to save generated key (required if --keyfile omitted)')

    # Decrypt command
    decrypt_parser = subparsers.add_parser('decrypt', help='Decrypt a file')
    decrypt_parser.add_argument('input', help='Input file path')
    decrypt_parser.add_argument('output', help='Output file path')
    decrypt_parser.add_argument('--keyfile', required=True, help='Path to key file')

    args = parser.parse_args()

    if args.command == 'encrypt':
        if args.keyfile:
            key = load_key(args.keyfile)
        else:
            if not args.savekey:
                print("Error: --savekey must be specified if --keyfile is omitted", file=sys.stderr)
                sys.exit(1)
            key = generate_key()
            with open(args.savekey, 'wb') as f:
                f.write(key.key_bytes)

        plaintext = read_file(args.input)
        ciphertext = encrypt(key, plaintext)
        write_file(args.output, ciphertext)
        print(f"Encryption complete. Output written to {args.output}")
        if not args.keyfile:
            print(f"New key generated and saved to {args.savekey}")

    elif args.command == 'decrypt':
        key = load_key(args.keyfile)
        ciphertext = read_file(args.input)
        try:
            plaintext = decrypt(key, ciphertext)
        except Exception as e:
            print(f"Decryption failed: {e}", file=sys.stderr)
            sys.exit(1)
        write_file(args.output, plaintext)
        print(f"Decryption complete. Output written to {args.output}")
