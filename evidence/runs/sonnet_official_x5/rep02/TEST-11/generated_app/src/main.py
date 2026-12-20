import sys
from src.cli import parse_arguments, validate_arguments
from src.file_handler import FileHandler
from src.encryption_service import EncryptionService
from src.exceptions import EncryptionError, DecryptionError, FileHandlerError


def main():
    """Main entry point for the encryption/decryption tool"""
    try:
        args = parse_arguments()
        
        is_valid, error_message = validate_arguments(args)
        if not is_valid:
            print(f"Error: {error_message}", file=sys.stderr)
            return 1
        
        file_handler = FileHandler()
        encryption_service = EncryptionService()
        
        if args.command == 'encrypt':
            print(f"Encrypting {args.input}...")
            plaintext = file_handler.read_plaintext(args.input)
            salt, iv, ciphertext = encryption_service.encrypt(plaintext, args.password)
            file_handler.write_encrypted(args.output, salt, iv, ciphertext)
            print(f"Successfully encrypted to {args.output}")
            return 0
        
        elif args.command == 'decrypt':
            print(f"Decrypting {args.input}...")
            salt, iv, ciphertext = file_handler.read_encrypted(args.input)
            plaintext = encryption_service.decrypt(salt, iv, ciphertext, args.password)
            file_handler.write_plaintext(args.output, plaintext)
            print(f"Successfully decrypted to {args.output}")
            return 0
        
    except FileHandlerError as e:
        print(f"File error: {str(e)}", file=sys.stderr)
        return 2
    except EncryptionError as e:
        print(f"Encryption error: {str(e)}", file=sys.stderr)
        return 3
    except DecryptionError as e:
        print(f"Decryption error: {str(e)}", file=sys.stderr)
        return 4
    except KeyboardInterrupt:
        print("\nOperation cancelled by user", file=sys.stderr)
        return 130
    except Exception as e:
        print(f"Unexpected error: {str(e)}", file=sys.stderr)
        return 5


if __name__ == '__main__':
    sys.exit(main())
