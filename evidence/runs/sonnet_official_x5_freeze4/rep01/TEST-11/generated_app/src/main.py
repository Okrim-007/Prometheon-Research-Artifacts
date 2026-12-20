"""Command-line entry point for file encryption/decryption tool."""

import argparse
import sys
from getpass import getpass
from src.crypto_service import EncryptionService
from src.file_handler import FileHandler


def encrypt_file(input_path: str, output_path: str, password: str) -> None:
    """Encrypt a file.
    
    Args:
        input_path: Path to input plaintext file
        output_path: Path to output encrypted file
        password: Encryption password
    """
    try:
        # Read input file
        print(f"Reading file: {input_path}")
        plaintext = FileHandler.read_file(input_path)
        
        # Encrypt data
        print("Encrypting...")
        crypto = EncryptionService(password)
        encrypted_data = crypto.encrypt(plaintext)
        
        # Write output file
        print(f"Writing encrypted file: {output_path}")
        FileHandler.write_file(output_path, encrypted_data)
        
        print("Encryption completed successfully.")
    except Exception as e:
        print(f"Error during encryption: {e}", file=sys.stderr)
        sys.exit(1)


def decrypt_file(input_path: str, output_path: str, password: str) -> None:
    """Decrypt a file.
    
    Args:
        input_path: Path to input encrypted file
        output_path: Path to output plaintext file
        password: Decryption password
    """
    try:
        # Read input file
        print(f"Reading encrypted file: {input_path}")
        encrypted_data = FileHandler.read_file(input_path)
        
        # Decrypt data
        print("Decrypting...")
        crypto = EncryptionService(password)
        plaintext = crypto.decrypt(encrypted_data)
        
        # Write output file
        print(f"Writing decrypted file: {output_path}")
        FileHandler.write_file(output_path, plaintext)
        
        print("Decryption completed successfully.")
    except Exception as e:
        print(f"Error during decryption: {e}", file=sys.stderr)
        sys.exit(1)


def main() -> None:
    """Main entry point for the application."""
    parser = argparse.ArgumentParser(
        description="File encryption/decryption tool using AES-256-CBC"
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Command to execute')
    subparsers.required = True
    
    # Encrypt subcommand
    encrypt_parser = subparsers.add_parser('encrypt', help='Encrypt a file')
    encrypt_parser.add_argument(
        'input',
        help='Input plaintext file path'
    )
    encrypt_parser.add_argument(
        'output',
        help='Output encrypted file path'
    )
    encrypt_parser.add_argument(
        '-p', '--password',
        help='Encryption password (will prompt if not provided)'
    )
    
    # Decrypt subcommand
    decrypt_parser = subparsers.add_parser('decrypt', help='Decrypt a file')
    decrypt_parser.add_argument(
        'input',
        help='Input encrypted file path'
    )
    decrypt_parser.add_argument(
        'output',
        help='Output plaintext file path'
    )
    decrypt_parser.add_argument(
        '-p', '--password',
        help='Decryption password (will prompt if not provided)'
    )
    
    args = parser.parse_args()
    
    # Get password from argument or prompt
    password = args.password
    if not password:
        password = getpass("Enter password: ")
        if not password:
            print("Error: Password cannot be empty", file=sys.stderr)
            sys.exit(1)
    
    # Execute command
    if args.command == 'encrypt':
        encrypt_file(args.input, args.output, password)
    elif args.command == 'decrypt':
        decrypt_file(args.input, args.output, password)


if __name__ == '__main__':
    main()
