import argparse
import getpass
import sys
from pathlib import Path

from src.crypto_utils import derive_key, encrypt_data, decrypt_data, generate_salt, generate_iv
from src.file_handler import read_file, write_file, read_encrypted_file, write_encrypted_file


def encrypt_command(args):
    """Handle the encrypt subcommand."""
    try:
        # Read input file
        plaintext = read_file(args.input)
        
        # Get password
        password = getpass.getpass("Enter encryption password: ")
        password_confirm = getpass.getpass("Confirm password: ")
        
        if password != password_confirm:
            print("Error: Passwords do not match", file=sys.stderr)
            return 1
        
        if not password:
            print("Error: Password cannot be empty", file=sys.stderr)
            return 1
        
        # Generate salt and IV
        salt = generate_salt()
        iv = generate_iv()
        
        # Derive key and encrypt
        key = derive_key(password, salt)
        ciphertext = encrypt_data(plaintext, key, iv)
        
        # Determine output path
        if args.output:
            output_path = args.output
        else:
            output_path = args.input + '.enc'
        
        # Write encrypted file
        write_encrypted_file(output_path, salt, iv, ciphertext)
        
        print(f"File encrypted successfully: {output_path}")
        return 0
        
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except PermissionError as e:
        print(f"Error: Permission denied - {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


def decrypt_command(args):
    """Handle the decrypt subcommand."""
    try:
        # Read encrypted file
        salt, iv, ciphertext = read_encrypted_file(args.input)
        
        # Get password
        password = getpass.getpass("Enter decryption password: ")
        
        if not password:
            print("Error: Password cannot be empty", file=sys.stderr)
            return 1
        
        # Derive key and decrypt
        key = derive_key(password, salt)
        
        try:
            plaintext = decrypt_data(ciphertext, key, iv)
        except ValueError as e:
            print("Error: Invalid password or corrupted file", file=sys.stderr)
            return 1
        
        # Determine output path
        if args.output:
            output_path = args.output
        else:
            input_path = Path(args.input)
            if input_path.suffix == '.enc':
                output_path = str(input_path.with_suffix(''))
            else:
                output_path = args.input + '.dec'
        
        # Write decrypted file
        write_file(output_path, plaintext)
        
        print(f"File decrypted successfully: {output_path}")
        return 0
        
    except FileNotFoundError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except PermissionError as e:
        print(f"Error: Permission denied - {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description='File encryption and decryption tool using AES-256-CBC'
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Command to execute', required=True)
    
    # Encrypt subcommand
    encrypt_parser = subparsers.add_parser('encrypt', help='Encrypt a file')
    encrypt_parser.add_argument('input', help='Input file to encrypt')
    encrypt_parser.add_argument('-o', '--output', help='Output encrypted file path (default: input.enc)')
    
    # Decrypt subcommand
    decrypt_parser = subparsers.add_parser('decrypt', help='Decrypt a file')
    decrypt_parser.add_argument('input', help='Input encrypted file to decrypt')
    decrypt_parser.add_argument('-o', '--output', help='Output decrypted file path (default: removes .enc or adds .dec)')
    
    args = parser.parse_args()
    
    if args.command == 'encrypt':
        return encrypt_command(args)
    elif args.command == 'decrypt':
        return decrypt_command(args)
    else:
        parser.print_help()
        return 1
