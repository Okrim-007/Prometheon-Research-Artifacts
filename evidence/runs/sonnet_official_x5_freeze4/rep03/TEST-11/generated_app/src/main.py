import sys
from pathlib import Path
from src.cli import parse_arguments, validate_arguments
from src.encryption_service import EncryptionService
from src.file_handler import FileHandler
from src.exceptions import EncryptionError, DecryptionError, FileHandlerError


def main() -> int:
    """Main entry point for encryption/decryption CLI"""
    try:
        args = parse_arguments()
        input_path, output_path, password = validate_arguments(args)
        
        if args.command == 'encrypt':
            plaintext = FileHandler.read_plaintext(input_path)
            salt, iv, ciphertext = EncryptionService.encrypt(plaintext, password)
            FileHandler.write_encrypted(output_path, salt, iv, ciphertext)
            print(f"Successfully encrypted {input_path} to {output_path}")
            return 0
        
        elif args.command == 'decrypt':
            salt, iv, ciphertext = FileHandler.read_encrypted(input_path)
            plaintext = EncryptionService.decrypt(ciphertext, password, salt, iv)
            FileHandler.write_plaintext(output_path, plaintext)
            print(f"Successfully decrypted {input_path} to {output_path}")
            return 0
        
        else:
            print(f"Unknown command: {args.command}", file=sys.stderr)
            return 1
    
    except (EncryptionError, DecryptionError, FileHandlerError) as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except ValueError as e:
        print(f"Validation error: {e}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("\nOperation cancelled by user", file=sys.stderr)
        return 130
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
