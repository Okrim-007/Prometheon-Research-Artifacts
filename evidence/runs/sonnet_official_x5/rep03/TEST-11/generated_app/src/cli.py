"""Command-line interface for file encryption and decryption."""
import argparse
import sys
import getpass
from pathlib import Path
from typing import Optional

from src.crypto_service import encrypt_data, decrypt_data
from src.file_handler import read_file_binary, write_file_binary, validate_file_path


def parse_arguments() -> argparse.Namespace:
    """Parse command-line arguments.
    
    Returns:
        Parsed arguments namespace
    """
    parser = argparse.ArgumentParser(
        description='Encrypt or decrypt files using AES-256-CBC encryption',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    subparsers = parser.add_subparsers(dest='command', required=True, help='Command to execute')
    
    # Encrypt subcommand
    encrypt_parser = subparsers.add_parser('encrypt', help='Encrypt a file')
    encrypt_parser.add_argument('input', help='Input file to encrypt')
    encrypt_parser.add_argument('-o', '--output', help='Output file path (default: input.enc)')
    
    # Decrypt subcommand
    decrypt_parser = subparsers.add_parser('decrypt', help='Decrypt a file')
    decrypt_parser.add_argument('input', help='Input file to decrypt')
    decrypt_parser.add_argument('-o', '--output', help='Output file path (default: removes .enc extension)')
    
    return parser.parse_args()


def get_output_path(input_path: str, output_path: Optional[str], is_encrypt: bool) -> str:
    """Determine output file path.
    
    Args:
        input_path: Input file path
        output_path: User-specified output path (may be None)
        is_encrypt: True if encrypting, False if decrypting
    
    Returns:
        Output file path
    """
    if output_path:
        return output_path
    
    input_pathobj = Path(input_path)
    
    if is_encrypt:
        return str(input_pathobj.with_suffix(input_pathobj.suffix + '.enc'))
    else:
        # Remove .enc extension if present
        if input_pathobj.suffix == '.enc':
            return str(input_pathobj.with_suffix(''))
        else:
            return str(input_pathobj.with_suffix('.dec'))


def main() -> int:
    """Main entry point for CLI.
    
    Returns:
        Exit code (0 for success, 1 for error)
    """
    args = parse_arguments()
    
    try:
        # Validate input file exists
        validate_file_path(args.input, must_exist=True)
        
        # Get password securely
        password = getpass.getpass('Enter password: ')
        if not password:
            print('Error: Password cannot be empty', file=sys.stderr)
            return 1
        
        # Determine output path
        output_path = get_output_path(args.input, args.output, args.command == 'encrypt')
        
        if args.command == 'encrypt':
            # Read input file
            plaintext = read_file_binary(args.input)
            
            # Encrypt data
            ciphertext = encrypt_data(plaintext, password)
            
            # Write encrypted file
            write_file_binary(output_path, ciphertext)
            
            print(f'Successfully encrypted {args.input} to {output_path}')
        
        elif args.command == 'decrypt':
            # Read encrypted file
            ciphertext = read_file_binary(args.input)
            
            # Decrypt data
            try:
                plaintext = decrypt_data(ciphertext, password)
            except ValueError as e:
                print(f'Error: Decryption failed. Wrong password or corrupted file.', file=sys.stderr)
                return 1
            
            # Write decrypted file
            write_file_binary(output_path, plaintext)
            
            print(f'Successfully decrypted {args.input} to {output_path}')
        
        return 0
    
    except FileNotFoundError as e:
        print(f'Error: {e}', file=sys.stderr)
        return 1
    except PermissionError as e:
        print(f'Error: {e}', file=sys.stderr)
        return 1
    except OSError as e:
        print(f'Error: {e}', file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print('\nOperation cancelled by user', file=sys.stderr)
        return 1
    except Exception as e:
        print(f'Unexpected error: {e}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
