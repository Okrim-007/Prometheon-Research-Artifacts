import argparse
from dataclasses import dataclass
from pathlib import Path


@dataclass
class CommandArgs:
    command: str
    input_file: Path
    output_file: Path
    password: str


def parse_arguments() -> CommandArgs:
    parser = argparse.ArgumentParser(
        description='File encryption and decryption tool using AES-256-CBC'
    )
    subparsers = parser.add_subparsers(dest='command', required=True)

    encrypt_parser = subparsers.add_parser('encrypt', help='Encrypt a file')
    encrypt_parser.add_argument('input_file', type=str, help='Path to input file')
    encrypt_parser.add_argument('output_file', type=str, help='Path to output encrypted file')
    encrypt_parser.add_argument('password', type=str, help='Encryption password')

    decrypt_parser = subparsers.add_parser('decrypt', help='Decrypt a file')
    decrypt_parser.add_argument('input_file', type=str, help='Path to encrypted file')
    decrypt_parser.add_argument('output_file', type=str, help='Path to output decrypted file')
    decrypt_parser.add_argument('password', type=str, help='Decryption password')

    args = parser.parse_args()

    return CommandArgs(
        command=args.command,
        input_file=Path(args.input_file),
        output_file=Path(args.output_file),
        password=args.password
    )
