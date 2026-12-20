import argparse
import sys
from src.encryption_engine import encrypt_file
from src.decryption_engine import decrypt_file

def main() -> None:
    """Parse arguments, handle user input, invoke workflows, report status."""
    parser = argparse.ArgumentParser(description="File encryption/decryption utility")
    subparsers = parser.add_subparsers(dest="command", help="Command to execute")
    
    encrypt_parser = subparsers.add_parser("encrypt", help="Encrypt a file")
    encrypt_parser.add_argument("input", help="Input plaintext file")
    encrypt_parser.add_argument("output", help="Output encrypted file")
    encrypt_parser.add_argument("-p", "--password", help="Encryption password")
    
    decrypt_parser = subparsers.add_parser("decrypt", help="Decrypt a file")
    decrypt_parser.add_argument("input", help="Input encrypted file")
    decrypt_parser.add_argument("output", help="Output plaintext file")
    decrypt_parser.add_argument("-p", "--password", help="Decryption password")
    
    args = parser.parse_args()
    
    if args.command == "encrypt":
        password = args.password or input("Enter encryption password: ")
        try:
            encrypt_file(args.input, args.output, password)
            print(f"File encrypted successfully: {args.output}")
        except Exception as e:
            print(f"Encryption failed: {e}", file=sys.stderr)
            sys.exit(1)
    elif args.command == "decrypt":
        password = args.password or input("Enter decryption password: ")
        try:
            decrypt_file(args.input, args.output, password)
            print(f"File decrypted successfully: {args.output}")
        except Exception as e:
            print(f"Decryption failed: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        parser.print_help()
        sys.exit(1)
