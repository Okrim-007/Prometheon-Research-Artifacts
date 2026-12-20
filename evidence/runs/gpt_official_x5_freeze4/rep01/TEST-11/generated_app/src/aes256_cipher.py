from encryption_key import EncryptionKey
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

class AES256Cipher:
    """AES-256 encryption and decryption with CBC mode and PKCS7 padding."""

    BLOCK_SIZE = 16  # AES block size in bytes

    def __init__(self, key: EncryptionKey):
        self.key = key.bytes

    def encrypt(self, plaintext: bytes) -> bytes:
        """Encrypt plaintext bytes.

        Returns:
            IV + ciphertext bytes
        """
        iv = AES.new(self.key, AES.MODE_CBC).iv
        cipher = AES.new(self.key, AES.MODE_CBC, iv)
        padded = pad(plaintext, self.BLOCK_SIZE)
        ciphertext = cipher.encrypt(padded)
        return iv + ciphertext

    def decrypt(self, iv_ciphertext: bytes) -> bytes:
        """Decrypt bytes containing IV + ciphertext.

        Args:
            iv_ciphertext: bytes with IV prepended

        Returns:
            Decrypted plaintext bytes
        """
        if len(iv_ciphertext) < self.BLOCK_SIZE:
            raise ValueError("Ciphertext too short to contain IV.")
        iv = iv_ciphertext[:self.BLOCK_SIZE]
        ciphertext = iv_ciphertext[self.BLOCK_SIZE:]
        cipher = AES.new(self.key, AES.MODE_CBC, iv)
        padded_plaintext = cipher.decrypt(ciphertext)
        plaintext = unpad(padded_plaintext, self.BLOCK_SIZE)
        return plaintext
