import sys
from pathlib import Path
from crypto import EncryptionKey
from workflows import encrypt_file, decrypt_file


def main() -> None:
    if len(sys.argv) < 4:
        print("Usage: cli.py <encrypt|decrypt> <key_hex> <file_path>")
        sys.exit(1)

    command = sys.argv[1].lower()
    key_hex = sys.argv[2]
    file_path = sys.argv[3]

    if len(key_hex) != 64:
        print("Key must be 64 hex characters (32 bytes)")
        sys.exit(1)

    try:
        key_bytes = bytes.fromhex(key_hex)
    except ValueError:
        print("Invalid hex key")
        sys.exit(1)

    key = EncryptionKey(key_bytes=key_bytes)

    if command == 'encrypt':
        encrypt_file(file_path, key)
        print(f"Encrypted file written to {file_path}.enc")
    elif command == 'decrypt':
        if not file_path.endswith('.enc'):
            print("To decrypt, file must have .enc suffix")
            sys.exit(1)
        decrypt_file(file_path, key)
        print(f"Decrypted file written to {file_path[:-4]}")
    else:
        print("Unknown command. Use 'encrypt' or 'decrypt'.")
        sys.exit(1)
