import argparse
from pathlib import Path
from typing import Tuple


def parse_arguments() -> argparse.Namespace:
    """Parse command-line arguments"""
    parser = argparse.ArgumentParser(
        description='File encryption and decryption tool using AES-256-CBC'
    )
    
    subparsers = parser.add_subparsers(dest='command', required=True, help='Command to execute')
    
    encrypt_parser = subparsers.add_parser('encrypt', help='Encrypt a file')
    encrypt_parser.add_argument('--input', '-i', required=True, help='Input plaintext file path')
    encrypt_parser.add_argument('--output', '-o', required=True, help='Output encrypted file path')
    encrypt_parser.add_argument('--password', '-p', required=True, help='Encryption password')
    
    decrypt_parser = subparsers.add_parser('decrypt', help='Decrypt a file')
    decrypt_parser.add_argument('--input', '-i', required=True, help='Input encrypted file path')
    decrypt_parser.add_argument('--output', '-o', required=True, help='Output plaintext file path')
    decrypt_parser.add_argument('--password', '-p', required=True, help='Decryption password')
    
    return parser.parse_args()


def validate_arguments(args: argparse.Namespace) -> Tuple[Path, Path, str]:
    """Validate and convert arguments to appropriate types"""
    input_path = Path(args.input)
    output_path = Path(args.output)
    password = args.password
    
    if args.command == 'encrypt':
        if not input_path.exists():
            raise ValueError(f"Input file does not exist: {input_path}")
        if not input_path.is_file():
            raise ValueError(f"Input path is not a file: {input_path}")
    elif args.command == 'decrypt':
        if not input_path.exists():
            raise ValueError(f"Input file does not exist: {input_path}")
        if not input_path.is_file():
            raise ValueError(f"Input path is not a file: {input_path}")
    
    if not password:
        raise ValueError("Password cannot be empty")
    
    return input_path, output_path, password
