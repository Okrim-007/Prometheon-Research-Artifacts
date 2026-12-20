from typing import Literal
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

class AES256Cipher:
    def __init__(self, key: bytes, mode: Literal['CBC', 'ECB'] = 'CBC', iv: bytes | None = None):
        if len(key) != 32:
            raise ValueError('Key must be 32 bytes for AES-256')
        self.key = key
        self.mode_name = mode
        if mode == 'CBC':
            if iv is None:
                raise ValueError('IV must be provided for CBC mode')
            if len(iv) != 16:
                raise ValueError('IV must be 16 bytes for AES CBC mode')
            self.iv = iv
            self.mode = AES.MODE_CBC
        elif mode == 'ECB':
            self.iv = None
            self.mode = AES.MODE_ECB
        else:
            raise ValueError(f'Unsupported mode: {mode}')

    def encrypt(self, plaintext: bytes) -> bytes:
        cipher = AES.new(self.key, self.mode, iv=self.iv) if self.iv else AES.new(self.key, self.mode)
        padded = pad(plaintext, AES.block_size)
        return cipher.encrypt(padded)

    def decrypt(self, ciphertext: bytes) -> bytes:
        cipher = AES.new(self.key, self.mode, iv=self.iv) if self.iv else AES.new(self.key, self.mode)
        decrypted = cipher.decrypt(ciphertext)
        return unpad(decrypted, AES.block_size)
