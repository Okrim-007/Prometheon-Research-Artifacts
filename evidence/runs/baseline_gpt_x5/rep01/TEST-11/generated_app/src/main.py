import os
import sys
import hashlib
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

BLOCK_SIZE = 16  # AES block size in bytes


def pad(data: bytes) -> bytes:
    padding_len = BLOCK_SIZE - len(data) % BLOCK_SIZE
    return data + bytes([padding_len]) * padding_len


def unpad(data: bytes) -> bytes:
    padding_len = data[-1]
    if padding_len < 1 or padding_len > BLOCK_SIZE:
        raise ValueError("Invalid padding")
    if data[-padding_len:] != bytes([padding_len]) * padding_len:
        raise ValueError("Invalid padding")
    return data[:-padding_len]


def derive_key(password: str) -> bytes:
    # Derive a 32-byte key from the password using SHA-256
    return hashlib.sha256(password.encode('utf-8')).digest()


def encrypt_file(input_path: str, output_path: str, password: str) -> None:
    key = derive_key(password)
    iv = get_random_bytes(BLOCK_SIZE)
    cipher = AES.new(key, AES.MODE_CBC, iv)

    with open(input_path, 'rb') as f_in:
        plaintext = f_in.read()

    padded = pad(plaintext)
    ciphertext = cipher.encrypt(padded)

    with open(output_path, 'wb') as f_out:
        f_out.write(iv + ciphertext)  # prepend IV for use in decryption


def decrypt_file(input_path: str, output_path: str, password: str) -> None:
    key = derive_key(password)

    with open(input_path, 'rb') as f_in:
        iv = f_in.read(BLOCK_SIZE)
        ciphertext = f_in.read()

    cipher = AES.new(key, AES.MODE_CBC, iv)
    padded_plaintext = cipher.decrypt(ciphertext)

    plaintext = unpad(padded_plaintext)

    with open(output_path, 'wb') as f_out:
        f_out.write(plaintext)


def print_usage():
    print("Usage:")
    print("  python main.py encrypt <input_file> <output_file> <password>")
    print("  python main.py decrypt <input_file> <output_file> <password>")


def main():
    if len(sys.argv) != 5:
        print_usage()
        sys.exit(1)

    command = sys.argv[1].lower()
    input_file = sys.argv[2]
    output_file = sys.argv[3]
    password = sys.argv[4]

    if not os.path.isfile(input_file):
        print(f"Error: Input file '{input_file}' does not exist.")
        sys.exit(1)

    try:
        if command == 'encrypt':
            encrypt_file(input_file, output_file, password)
            print(f"File encrypted successfully to '{output_file}'.")
        elif command == 'decrypt':
            decrypt_file(input_file, output_file, password)
            print(f"File decrypted successfully to '{output_file}'.")
        else:
            print_usage()
            sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
