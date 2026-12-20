from src.crypto_config import CryptoConfig


def read_file(filepath: str) -> bytes:
    with open(filepath, 'rb') as f:
        return f.read()


def write_encrypted_file(filepath: str, salt: bytes, iv: bytes, ciphertext: bytes) -> None:
    with open(filepath, 'wb') as f:
        f.write(salt)
        f.write(iv)
        f.write(ciphertext)


def read_encrypted_file(filepath: str) -> tuple[bytes, bytes, bytes]:
    with open(filepath, 'rb') as f:
        data = f.read()
    
    if len(data) < CryptoConfig.SALT_SIZE + CryptoConfig.IV_SIZE:
        raise ValueError("Encrypted file is corrupted or too short")
    
    salt = data[:CryptoConfig.SALT_SIZE]
    iv = data[CryptoConfig.SALT_SIZE:CryptoConfig.SALT_SIZE + CryptoConfig.IV_SIZE]
    ciphertext = data[CryptoConfig.SALT_SIZE + CryptoConfig.IV_SIZE:]
    
    return salt, iv, ciphertext


def write_decrypted_file(filepath: str, plaintext: bytes) -> None:
    with open(filepath, 'wb') as f:
        f.write(plaintext)
