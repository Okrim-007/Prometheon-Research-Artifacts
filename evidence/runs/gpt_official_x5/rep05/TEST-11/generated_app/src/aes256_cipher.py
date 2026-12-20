import ctypes
import ctypes.wintypes
import os
from typing import Tuple
from src.encryption_key import EncryptionKey

class AES256Cipher:
    def __init__(self, key: EncryptionKey, iv: bytes):
        if len(iv) != 16:
            raise ValueError('IV must be 16 bytes for AES')
        self.key = key.key_bytes
        self.iv = iv

        # Load Windows Cryptography API: BCrypt
        self.bcrypt = ctypes.WinDLL('bcrypt.dll')

        # Constants
        self.BCRYPT_AES_ALGORITHM = ctypes.create_unicode_buffer('AES')
        self.BCRYPT_CHAIN_MODE_CBC = ctypes.create_unicode_buffer('ChainingModeCBC')

        self.handle = ctypes.c_void_p()
        self._open_algorithm_provider()
        self._set_chain_mode()
        self._generate_key_object()

    def _open_algorithm_provider(self):
        status = self.bcrypt.BCryptOpenAlgorithmProvider(
            ctypes.byref(self.handle),
            self.BCRYPT_AES_ALGORITHM,
            None,
            0
        )
        if status != 0:
            raise RuntimeError(f'BCryptOpenAlgorithmProvider failed with status {status}')

    def _set_chain_mode(self):
        status = self.bcrypt.BCryptSetProperty(
            self.handle,
            self.BCRYPT_CHAIN_MODE_CBC,
            ctypes.byref(ctypes.create_string_buffer(b'CBC')),
            3,
            0
        )
        if status != 0:
            raise RuntimeError(f'BCryptSetProperty failed with status {status}')

    def _generate_key_object(self):
        # Get the size of the key object
        size = ctypes.c_ulong()
        result = self.bcrypt.BCryptGetProperty(
            self.handle,
            ctypes.create_string_buffer(b'ObjectLength'),
            None,
            0,
            ctypes.byref(size),
            0
        )
        if result != 0:
            raise RuntimeError(f'BCryptGetProperty(ObjectLength) failed with status {result}')

        self.key_object = (ctypes.c_ubyte * size.value)()

        # Generate symmetric key
        status = self.bcrypt.BCryptGenerateSymmetricKey(
            self.handle,
            ctypes.byref(self.key_object),
            size.value,
            self.key,
            len(self.key),
            0
        )
        if status != 0:
            raise RuntimeError(f'BCryptGenerateSymmetricKey failed with status {status}')

    def encrypt(self, plaintext: bytes) -> bytes:
        # Pad plaintext to multiple of 16 bytes (PKCS7)
        pad_len = 16 - (len(plaintext) % 16)
        padded = plaintext + bytes([pad_len] * pad_len)

        ciphertext = (ctypes.c_ubyte * len(padded))()
        result_len = ctypes.c_ulong()

        status = self.bcrypt.BCryptEncrypt(
            ctypes.byref(self.key_object),
            padded,
            len(padded),
            None,
            self.iv,
            len(self.iv),
            ciphertext,
            len(padded),
            ctypes.byref(result_len),
            0
        )
        if status != 0:
            raise RuntimeError(f'BCryptEncrypt failed with status {status}')

        return bytes(ciphertext[:result_len.value])

    def decrypt(self, ciphertext: bytes) -> bytes:
        plaintext = (ctypes.c_ubyte * len(ciphertext))()
        result_len = ctypes.c_ulong()

        status = self.bcrypt.BCryptDecrypt(
            ctypes.byref(self.key_object),
            ciphertext,
            len(ciphertext),
            None,
            self.iv,
            len(self.iv),
            plaintext,
            len(ciphertext),
            ctypes.byref(result_len),
            0
        )
        if status != 0:
            raise RuntimeError(f'BCryptDecrypt failed with status {status}')

        # Remove PKCS7 padding
        data = bytes(plaintext[:result_len.value])
        pad_len = data[-1]
        if pad_len < 1 or pad_len > 16:
            raise ValueError('Invalid padding')
        return data[:-pad_len]
