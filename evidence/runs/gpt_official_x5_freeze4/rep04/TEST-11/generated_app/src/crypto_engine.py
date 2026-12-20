from Crypto.Cipher import AES
from src.crypto_config import CipherConfig
from src.encryption_key import EncryptionKey


def encrypt_data(key: EncryptionKey, config: CipherConfig, plaintext: bytes) -> bytes:
    if config.algorithm != 'AES' or config.mode != 'CBC':
        raise ValueError('Unsupported algorithm or mode')
    cipher = AES.new(key.key_bytes, AES.MODE_CBC, config.iv)
    # PKCS7 padding
    pad_len = 16 - (len(plaintext) % 16)
    padding = bytes([pad_len] * pad_len)
    padded = plaintext + padding
    ciphertext = cipher.encrypt(padded)
    return ciphertext


def decrypt_data(key: EncryptionKey, config: CipherConfig, ciphertext: bytes) -> bytes:
    if config.algorithm != 'AES' or config.mode != 'CBC':
        raise ValueError('Unsupported algorithm or mode')
    cipher = AES.new(key.key_bytes, AES.MODE_CBC, config.iv)
    padded = cipher.decrypt(ciphertext)
    # Remove PKCS7 padding
    pad_len = padded[-1]
    if pad_len < 1 or pad_len > 16:
        raise ValueError('Invalid padding')
    plaintext = padded[:-pad_len]
    return plaintext
