import argparse
import getpass
import sys
from src.encryption_service import encrypt_file
from src.decryption_service import decrypt_file
from cryptography.hazmat.primitives import padding


def main():
    parser = argparse.ArgumentParser(description='File encryption and decryption tool using AES-256')
    parser.add_argument('command', choices=['encrypt', 'decrypt'], help='Operation to perform')
    parser.add_argument('input_file', help='Path to input file')
    parser.add_argument('output_file', help='Path to output file')
    parser.add_argument('-p', '--password', help='Password (will prompt if not provided)')
    
    args = parser.parse_args()
    
    if args.password:
        password = args.password
    else:
        password = getpass.getpass('Enter password: ')
    
    if not password:
        print('Error: Password cannot be empty', file=sys.stderr)
        sys.exit(1)
    
    try:
        if args.command == 'encrypt':
            encrypt_file(args.input_file, args.output_file, password)
            print(f'Successfully encrypted {args.input_file} to {args.output_file}')
        elif args.command == 'decrypt':
            decrypt_file(args.input_file, args.output_file, password)
            print(f'Successfully decrypted {args.input_file} to {args.output_file}')
    except FileNotFoundError as e:
        print(f'Error: File not found - {e}', file=sys.stderr)
        sys.exit(1)
    except PermissionError as e:
        print(f'Error: Permission denied - {e}', file=sys.stderr)
        sys.exit(1)
    except padding.PaddingError:
        print('Error: Invalid password or corrupted file', file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(f'Error: {e}', file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f'Error: An unexpected error occurred - {e}', file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
