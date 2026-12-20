import argparse
import sys
from src.encryption_service import encrypt_file
from src.decryption_service import decrypt_file

def main():
    parser = argparse.ArgumentParser(description="File encryption and decryption utility")
    subparsers = parser.add_subparsers(dest="command", help="Command to execute")
    
    encrypt_parser = subparsers.add_parser("encrypt", help="Encrypt a file")
    encrypt_parser.add_argument("input", help="Input file path")
    encrypt_parser.add_argument("output", help="Output encrypted file path")
    encrypt_parser.add_argument("-p", "--password", required=True, help="Password for encryption")
    
    decrypt_parser = subparsers.add_parser("decrypt", help="Decrypt a file")
    decrypt_parser.add_argument("input", help="Input encrypted file path")
    decrypt_parser.add_argument("output", help="Output decrypted file path")
    decrypt_parser.add_argument("-p", "--password", required=True, help="Password for decryption")
    
    args = parser.parse_args()
    
    if args.command == "encrypt":
        try:
            encrypt_file(args.input, args.output, args.password)
            print(f"File encrypted successfully: {args.output}")
        except Exception as e:
            print(f"Encryption failed: {e}", file=sys.stderr)
            sys.exit(1)
    elif args.command == "decrypt":
        try:
            decrypt_file(args.input, args.output, args.password)
            print(f"File decrypted successfully: {args.output}")
        except Exception as e:
            print(f"Decryption failed: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        parser.print_help()
        sys.exit(1)

if __name__ == "__main__":
    main()
