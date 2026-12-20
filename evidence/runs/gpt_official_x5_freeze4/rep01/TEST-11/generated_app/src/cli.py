import argparse
from file_io import read_file, write_file
from encryption_key import generate_key, EncryptionKey
from aes256_cipher import AES256Cipher


def main() -> None:
    parser = argparse.ArgumentParser(description="Encrypt or decrypt files using AES-256 CBC.")
    subparsers = parser.add_subparsers(dest='command', required=True)

    encrypt_parser = subparsers.add_parser('encrypt', help='Encrypt a file')
    encrypt_parser.add_argument('input', help='Input file path')
    encrypt_parser.add_argument('output', help='Output file path')
    encrypt_parser.add_argument('--keyfile', help='File to read/write encryption key')

    decrypt_parser = subparsers.add_parser('decrypt', help='Decrypt a file')
    decrypt_parser.add_argument('input', help='Input file path')
    decrypt_parser.add_argument('output', help='Output file path')
    decrypt_parser.add_argument('keyfile', help='File containing encryption key')

    args = parser.parse_args()

    if args.command == 'encrypt':
        plaintext = read_file(args.input, 'rb')

        if args.keyfile:
            try:
                key_bytes = read_file(args.keyfile, 'rb')
                key = EncryptionKey(key_bytes)
            except Exception:
                key = generate_key()
                write_file(args.keyfile, key.bytes, 'wb')
        else:
            key = generate_key()

        cipher = AES256Cipher(key)
        ciphertext = cipher.encrypt(plaintext)
        write_file(args.output, ciphertext, 'wb')

        if not args.keyfile:
            print("Encryption key (hex):", key.bytes.hex())
        else:
            print(f"Encryption key saved to {args.keyfile}")

    elif args.command == 'decrypt':
        ciphertext = read_file(args.input, 'rb')
        key_bytes = read_file(args.keyfile, 'rb')
        key = EncryptionKey(key_bytes)
        cipher = AES256Cipher(key)
        try:
            plaintext = cipher.decrypt(ciphertext)
        except Exception as e:
            print(f"Decryption failed: {e}")
            return
        write_file(args.output, plaintext, 'wb')
        print(f"Decrypted file written to {args.output}")
