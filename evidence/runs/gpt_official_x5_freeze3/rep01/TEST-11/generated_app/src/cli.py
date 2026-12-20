import argparse
import base64
from entities import FileData, EncryptionKey, CipherConfig
from file_io import read_file_bytes, write_file_bytes
from crypto import generate_key, generate_iv, encrypt_bytes, decrypt_bytes


def main() -> None:
    parser = argparse.ArgumentParser(description='File encryptor/decryptor using AES-256 CBC with PKCS7 padding')
    subparsers = parser.add_subparsers(dest='command', required=True)

    encrypt_parser = subparsers.add_parser('encrypt', help='Encrypt a file')
    encrypt_parser.add_argument('input', help='Input file path')
    encrypt_parser.add_argument('output', help='Output file path')
    encrypt_parser.add_argument('--key', help='Base64-encoded key (optional, will generate if missing)')
    encrypt_parser.add_argument('--iv', help='Base64-encoded IV (optional, will generate if missing)')

    decrypt_parser = subparsers.add_parser('decrypt', help='Decrypt a file')
    decrypt_parser.add_argument('input', help='Input file path')
    decrypt_parser.add_argument('output', help='Output file path')
    decrypt_parser.add_argument('--key', required=True, help='Base64-encoded key')
    decrypt_parser.add_argument('--iv', required=True, help='Base64-encoded IV')

    args = parser.parse_args()

    if args.command == 'encrypt':
        file_data = FileData(path=args.input, data=read_file_bytes(args.input))

        if args.key:
            key_bytes = base64.b64decode(args.key)
            if len(key_bytes) != 32:
                print('Error: Key must be 32 bytes (base64 decoded)')
                return
            key = EncryptionKey(key=key_bytes)
        else:
            key = generate_key()

        if args.iv:
            iv_bytes = base64.b64decode(args.iv)
            if len(iv_bytes) != 16:
                print('Error: IV must be 16 bytes (base64 decoded)')
                return
            iv = CipherConfig(iv=iv_bytes)
        else:
            iv = generate_iv()

        ciphertext = encrypt_bytes(key, iv, file_data.data)
        write_file_bytes(args.output, ciphertext)

        print('Encryption successful.')
        print('Key (base64):', base64.b64encode(key.key).decode('utf-8'))
        print('IV (base64):', base64.b64encode(iv.iv).decode('utf-8'))

    elif args.command == 'decrypt':
        file_data = FileData(path=args.input, data=read_file_bytes(args.input))

        key_bytes = base64.b64decode(args.key)
        iv_bytes = base64.b64decode(args.iv)

        if len(key_bytes) != 32:
            print('Error: Key must be 32 bytes (base64 decoded)')
            return
        if len(iv_bytes) != 16:
            print('Error: IV must be 16 bytes (base64 decoded)')
            return

        key = EncryptionKey(key=key_bytes)
        iv = CipherConfig(iv=iv_bytes)

        plaintext = decrypt_bytes(key, iv, file_data.data)
        write_file_bytes(args.output, plaintext)

        print('Decryption successful.')
