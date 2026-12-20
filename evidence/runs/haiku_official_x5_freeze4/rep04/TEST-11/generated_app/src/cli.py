import argparse
import sys
from src.encryption_service import encrypt_file, decrypt_file
from src.fileops import write_file

def parse_arguments():
    parser = argparse.ArgumentParser(
        description='File encryption and decryption utility using AES-256-GCM'
    )
    subparsers = parser.add_subparsers(dest='command', help='Command to execute')
    
    encrypt_parser = subparsers.add_parser('encrypt', help='Encrypt a file')
    encrypt_parser.add_argument('file', help='Path to file to encrypt')
    encrypt_parser.add_argument('-p', '--password', help='Encryption password (prompted if not provided)')
    
    decrypt_parser = subparsers.add_parser('decrypt', help='Decrypt a file')
    decrypt_parser.add_argument('file_id', help='File ID to decrypt')
    decrypt_parser.add_argument('-p', '--password', help='Decryption password (prompted if not provided)')
    decrypt_parser.add_argument('-o', '--output', help='Output file path')
    
    return parser.parse_args()

def main():
    args = parse_arguments()
    
    if args.command == 'encrypt':
        try:
            file_id, key_id, output_path = encrypt_file(args.file, args.password)
            print(f"File encrypted successfully")
            print(f"File ID: {file_id}")
            print(f"Key ID: {key_id}")
            print(f"Output: {output_path}")
        except Exception as e:
            print(f"Encryption failed: {e}", file=sys.stderr)
            sys.exit(1)
    
    elif args.command == 'decrypt':
        try:
            plaintext, original_filename = decrypt_file(args.file_id, args.password)
            output_path = args.output or original_filename
            write_file(output_path, plaintext)
            print(f"File decrypted successfully")
            print(f"Output: {output_path}")
        except Exception as e:
            print(f"Decryption failed: {e}", file=sys.stderr)
            sys.exit(1)
    
    else:
        print("No command specified. Use -h for help.", file=sys.stderr)
        sys.exit(1)
