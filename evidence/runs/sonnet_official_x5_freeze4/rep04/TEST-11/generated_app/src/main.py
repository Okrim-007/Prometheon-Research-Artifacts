"""Command-line entry point for file encryption and decryption."""

import argparse
import sys
from pathlib import Path

from src.encryption import EncryptionService
from src.file_handler import FileHandler


def main():
    """Main entry point for the encryption/decryption tool."""
    parser = argparse.ArgumentParser(
        description='Encrypt or decrypt files using AES-256-CBC encryption'
    )
    
    parser.add_argument(
        'mode',
        choices=['encrypt', 'decrypt'],
        help='Operation mode: encrypt or decrypt'
    )
    
    parser.add_argument(
        'input',
        help='Path to the input file'
    )
    
    parser.add_argument(
        'output',
        help='Path to the output file'
    )
    
    parser.add_argument(
        'password',
        help='Password for encryption/decryption'
    )
    
    args = parser.parse_args()
    
    # Initialize services
    encryption_service = EncryptionService()
    file_handler = FileHandler()
    
    try:
        # Validate output path
        file_handler.validate_output_path(args.output)
        
        # Read input file
        print(f"Reading input file: {args.input}")
        input_data = file_handler.read_file(args.input)
        
        # Perform operation
        if args.mode == 'encrypt':
            print("Encrypting data...")
            output_data = encryption_service.encrypt(input_data, args.password)
            print(f"Encryption complete. Writing to: {args.output}")
        else:  # decrypt
            print("Decrypting data...")
            try:
                output_data = encryption_service.decrypt(input_data, args.password)
                print(f"Decryption complete. Writing to: {args.output}")
            except ValueError as e:
                print(f"Error: {e}", file=sys.stderr)
                print("This may indicate an incorrect password or corrupted file.", file=sys.stderr)
                sys.exit(1)
        
        # Write output file
        file_handler.write_file(args.output, output_data)
        print("Operation completed successfully.")
        
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except PermissionError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except IOError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
