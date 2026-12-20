import sys
from encryption_key import generate_key, load_key
from crypto_service import encrypt_file, decrypt_file


def print_usage():
    print('Usage:')
    print('  python cli.py genkey <keyfile>')
    print('  python cli.py encrypt <keyfile> <inputfile> <outputfile>')
    print('  python cli.py decrypt <keyfile> <inputfile> <outputfile>')


def main():
    if len(sys.argv) < 3:
        print_usage()
        sys.exit(1)

    command = sys.argv[1].lower()

    if command == 'genkey':
        if len(sys.argv) != 3:
            print_usage()
            sys.exit(1)
        keyfile = sys.argv[2]
        key = generate_key()
        with open(keyfile, 'wb') as f:
            f.write(key.key_bytes)
        print(f'Key generated and saved to {keyfile}')

    elif command == 'encrypt':
        if len(sys.argv) != 5:
            print_usage()
            sys.exit(1)
        keyfile, infile, outfile = sys.argv[2], sys.argv[3], sys.argv[4]
        key = load_key(keyfile)
        encrypt_file(infile, outfile, key)
        print(f'File encrypted and saved to {outfile}')

    elif command == 'decrypt':
        if len(sys.argv) != 5:
            print_usage()
            sys.exit(1)
        keyfile, infile, outfile = sys.argv[2], sys.argv[3], sys.argv[4]
        key = load_key(keyfile)
        decrypt_file(infile, outfile, key)
        print(f'File decrypted and saved to {outfile}')

    else:
        print_usage()
        sys.exit(1)


if __name__ == '__main__':
    main()
