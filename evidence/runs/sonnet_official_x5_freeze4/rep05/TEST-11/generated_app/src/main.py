import sys
from src.cli import parse_arguments
from src.encryption_service import EncryptionService
from src.file_handler import FileHandler


def main():
    try:
        args = parse_arguments()
        encryption_service = EncryptionService()
        file_handler = FileHandler()

        if args.command == 'encrypt':
            plaintext = file_handler.read_plaintext(args.input_file)
            salt, iv, ciphertext = encryption_service.encrypt(plaintext, args.password)
            file_handler.write_encrypted(args.output_file, salt, iv, ciphertext)
            print(f'File encrypted successfully: {args.output_file}')

        elif args.command == 'decrypt':
            salt, iv, ciphertext = file_handler.read_encrypted(args.input_file)
            plaintext = encryption_service.decrypt(ciphertext, args.password, salt, iv)
            file_handler.write_plaintext(args.output_file, plaintext)
            print(f'File decrypted successfully: {args.output_file}')

    except FileNotFoundError as e:
        print(f'Error: {e}', file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(f'Error: {e}', file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f'Unexpected error: {e}', file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
