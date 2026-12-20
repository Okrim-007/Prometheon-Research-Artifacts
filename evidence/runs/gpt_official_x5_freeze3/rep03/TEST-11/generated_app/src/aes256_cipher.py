from encryption_key import EncryptionKey
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

class AES256Cipher:
    def __init__(self, key: EncryptionKey):
        self.key = key.key

    def encrypt(self, data: bytes) -> bytes:
        cipher = AES.new(self.key, AES.MODE_CBC)
        ct_bytes = cipher.encrypt(pad(data, AES.block_size))
        return cipher.iv + ct_bytes

    def decrypt(self, data: bytes) -> bytes:
        iv = data[:AES.block_size]
        ct = data[AES.block_size:]
        cipher = AES.new(self.key, AES.MODE_CBC, iv)
        pt = unpad(cipher.decrypt(ct), AES.block_size)
        return pt
