import argparse
from file_io import read_file, write_file
from encryption_key import generate_key, load_key, save_key, EncryptionKey
from aes256_cipher import AES256Cipher


def main():
    parser = argparse.ArgumentParser(description='File encryptor/decryptor using AES-256 CBC')
    subparsers = parser.add_subparsers(dest='command', required=True)

    # Generate key
    genkey_parser = subparsers.add_parser('genkey', help='Generate a new AES-256 key')
    genkey_parser.add_argument('keyfile', help='Path to save the generated key')

    # Encrypt
    encrypt_parser = subparsers.add_parser('encrypt', help='Encrypt a file')
    encrypt_parser.add_argument('keyfile', help='Path to AES-256 key file')
    encrypt_parser.add_argument('infile', help='Input plaintext file')
    encrypt_parser.add_argument('outfile', help='Output encrypted file')

    # Decrypt
    decrypt_parser = subparsers.add_parser('decrypt', help='Decrypt a file')
    decrypt_parser.add_argument('keyfile', help='Path to AES-256 key file')
    decrypt_parser.add_argument('infile', help='Input encrypted file')
    decrypt_parser.add_argument('outfile', help='Output decrypted file')

    args = parser.parse_args()

    if args.command == 'genkey':
        key = generate_key()
        save_key(args.keyfile, key)
        print(f'Key generated and saved to {args.keyfile}')

    elif args.command == 'encrypt':
        key = load_key(args.keyfile)
        plaintext = read_file(args.infile)
        cipher = AES256Cipher(key)
        ciphertext = cipher.encrypt(plaintext)
        write_file(args.outfile, ciphertext)
        print(f'File encrypted and saved to {args.outfile}')

    elif args.command == 'decrypt':
        key = load_key(args.keyfile)
        ciphertext = read_file(args.infile)
        cipher = AES256Cipher(key)
        try:
            plaintext = cipher.decrypt(ciphertext)
        except ValueError as e:
            print(f'Decryption failed: {e}')
            return
        write_file(args.outfile, plaintext)
        print(f'File decrypted and saved to {args.outfile}')
