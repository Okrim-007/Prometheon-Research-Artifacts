import argparse
from pathlib import Path


def parse_arguments():
    """Parse command-line arguments"""
    parser = argparse.ArgumentParser(
        description='File encryption and decryption tool using AES-256-CBC',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Command to execute', required=True)
    
    # Encrypt subcommand
    encrypt_parser = subparsers.add_parser('encrypt', help='Encrypt a file')
    encrypt_parser.add_argument(
        '-i', '--input',
        required=True,
        help='Input file to encrypt'
    )
    encrypt_parser.add_argument(
        '-o', '--output',
        required=True,
        help='Output encrypted file'
    )
    encrypt_parser.add_argument(
        '-p', '--password',
        required=True,
        help='Encryption password'
    )
    
    # Decrypt subcommand
    decrypt_parser = subparsers.add_parser('decrypt', help='Decrypt a file')
    decrypt_parser.add_argument(
        '-i', '--input',
        required=True,
        help='Input encrypted file'
    )
    decrypt_parser.add_argument(
        '-o', '--output',
        required=True,
        help='Output decrypted file'
    )
    decrypt_parser.add_argument(
        '-p', '--password',
        required=True,
        help='Decryption password'
    )
    
    return parser.parse_args()


def validate_arguments(args):
    """Validate parsed arguments
    
    Args:
        args: Parsed arguments from argparse
        
    Returns:
        tuple: (is_valid, error_message)
    """
    input_path = Path(args.input)
    
    if args.command == 'encrypt':
        if not input_path.exists():
            return False, f"Input file does not exist: {args.input}"
        if not input_path.is_file():
            return False, f"Input path is not a file: {args.input}"
    
    if args.command == 'decrypt':
        if not input_path.exists():
            return False, f"Input file does not exist: {args.input}"
        if not input_path.is_file():
            return False, f"Input path is not a file: {args.input}"
    
    if not args.password or len(args.password) == 0:
        return False, "Password cannot be empty"
    
    output_path = Path(args.output)
    if output_path.exists() and output_path.is_dir():
        return False, f"Output path is a directory: {args.output}"
    
    return True, None
