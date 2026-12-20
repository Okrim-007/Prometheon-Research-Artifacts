import os
import sys
import argparse
from hashlib import sha256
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
    return sha256(password.encode('utf-8')).digest()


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

    try:
        plaintext = unpad(padded_plaintext)
    except ValueError as e:
        print(f"Decryption failed: {e}")
        sys.exit(1)

    with open(output_path, 'wb') as f_out:
        f_out.write(plaintext)


def main():
    parser = argparse.ArgumentParser(description="AES-256 File Encryptor/Decryptor")
    parser.add_argument('mode', choices=['encrypt', 'decrypt'], help='Mode: encrypt or decrypt')
    parser.add_argument('input', help='Input file path')
    parser.add_argument('output', help='Output file path')
    parser.add_argument('password', help='Password for encryption/decryption')

    args = parser.parse_args()

    if not os.path.isfile(args.input):
        print(f"Input file does not exist: {args.input}")
        sys.exit(1)

    if args.mode == 'encrypt':
        encrypt_file(args.input, args.output, args.password)
        print(f"File encrypted successfully to {args.output}")
    else:
        decrypt_file(args.input, args.output, args.password)
        print(f"File decrypted successfully to {args.output}")


if __name__ == '__main__':
    main()
