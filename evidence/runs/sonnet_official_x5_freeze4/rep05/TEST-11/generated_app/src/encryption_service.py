import os
import hashlib
import hmac
from typing import Tuple


class EncryptionService:
    def __init__(self, iterations: int = 100000):
        self.iterations = iterations
        self.key_length = 32
        self.block_size = 16

    def derive_key(self, password: str, salt: bytes) -> bytes:
        return hashlib.pbkdf2_hmac(
            'sha256',
            password.encode('utf-8'),
            salt,
            self.iterations,
            dklen=self.key_length
        )

    def _xor_bytes(self, a: bytes, b: bytes) -> bytes:
        return bytes(x ^ y for x, y in zip(a, b))

    def _pad(self, data: bytes) -> bytes:
        padding_length = self.block_size - (len(data) % self.block_size)
        padding = bytes([padding_length] * padding_length)
        return data + padding

    def _unpad(self, data: bytes) -> bytes:
        padding_length = data[-1]
        if padding_length > self.block_size or padding_length == 0:
            raise ValueError('Invalid padding')
        for i in range(padding_length):
            if data[-(i + 1)] != padding_length:
                raise ValueError('Invalid padding')
        return data[:-padding_length]

    def encrypt(self, plaintext: bytes, password: str) -> Tuple[bytes, bytes, bytes]:
        salt = os.urandom(16)
        iv = os.urandom(self.block_size)
        key = self.derive_key(password, salt)

        padded_plaintext = self._pad(plaintext)
        ciphertext = bytearray()
        previous_block = iv

        for i in range(0, len(padded_plaintext), self.block_size):
            block = padded_plaintext[i:i + self.block_size]
            xored = self._xor_bytes(block, previous_block)
            encrypted_block = self._aes_encrypt_block(xored, key)
            ciphertext.extend(encrypted_block)
            previous_block = encrypted_block

        return salt, iv, bytes(ciphertext)

    def decrypt(self, ciphertext: bytes, password: str, salt: bytes, iv: bytes) -> bytes:
        key = self.derive_key(password, salt)
        plaintext = bytearray()
        previous_block = iv

        if len(ciphertext) % self.block_size != 0:
            raise ValueError('Invalid encrypted file format: ciphertext length not multiple of block size')

        for i in range(0, len(ciphertext), self.block_size):
            block = ciphertext[i:i + self.block_size]
            decrypted_block = self._aes_decrypt_block(block, key)
            xored = self._xor_bytes(decrypted_block, previous_block)
            plaintext.extend(xored)
            previous_block = block

        try:
            return self._unpad(bytes(plaintext))
        except ValueError:
            raise ValueError('Incorrect password or corrupted file')

    def _aes_encrypt_block(self, block: bytes, key: bytes) -> bytes:
        state = list(block)
        round_keys = self._key_expansion(key)

        state = self._add_round_key(state, round_keys[0:16])

        for round_num in range(1, 14):
            state = self._sub_bytes(state)
            state = self._shift_rows(state)
            state = self._mix_columns(state)
            state = self._add_round_key(state, round_keys[round_num * 16:(round_num + 1) * 16])

        state = self._sub_bytes(state)
        state = self._shift_rows(state)
        state = self._add_round_key(state, round_keys[224:240])

        return bytes(state)

    def _aes_decrypt_block(self, block: bytes, key: bytes) -> bytes:
        state = list(block)
        round_keys = self._key_expansion(key)

        state = self._add_round_key(state, round_keys[224:240])

        for round_num in range(13, 0, -1):
            state = self._inv_shift_rows(state)
            state = self._inv_sub_bytes(state)
            state = self._add_round_key(state, round_keys[round_num * 16:(round_num + 1) * 16])
            state = self._inv_mix_columns(state)

        state = self._inv_shift_rows(state)
        state = self._inv_sub_bytes(state)
        state = self._add_round_key(state, round_keys[0:16])

        return bytes(state)

    def _key_expansion(self, key: bytes) -> list:
        s_box = self._get_s_box()
        rcon = [0x01, 0x02, 0x04, 0x08, 0x10, 0x20, 0x40, 0x80, 0x1B, 0x36]
        
        w = list(key)
        
        for i in range(32, 240, 4):
            temp = w[i - 4:i]
            
            if i % 32 == 0:
                temp = [s_box[b] for b in temp[1:] + temp[:1]]
                temp[0] ^= rcon[(i // 32) - 1]
            elif i % 32 == 16:
                temp = [s_box[b] for b in temp]
            
            for j in range(4):
                w.append(w[i - 32 + j] ^ temp[j])
        
        return w

    def _add_round_key(self, state: list, round_key: list) -> list:
        return [state[i] ^ round_key[i] for i in range(16)]

    def _sub_bytes(self, state: list) -> list:
        s_box = self._get_s_box()
        return [s_box[b] for b in state]

    def _inv_sub_bytes(self, state: list) -> list:
        inv_s_box = self._get_inv_s_box()
        return [inv_s_box[b] for b in state]

    def _shift_rows(self, state: list) -> list:
        return [
            state[0], state[5], state[10], state[15],
            state[4], state[9], state[14], state[3],
            state[8], state[13], state[2], state[7],
            state[12], state[1], state[6], state[11]
        ]

    def _inv_shift_rows(self, state: list) -> list:
        return [
            state[0], state[13], state[10], state[7],
            state[4], state[1], state[14], state[11],
            state[8], state[5], state[2], state[15],
            state[12], state[9], state[6], state[3]
        ]

    def _mix_columns(self, state: list) -> list:
        result = []
        for i in range(4):
            col = [state[i], state[i + 4], state[i + 8], state[i + 12]]
            mixed = self._mix_column(col)
            result.extend(mixed)
        
        reordered = [0] * 16
        for i in range(16):
            reordered[i] = result[(i % 4) * 4 + i // 4]
        return reordered

    def _inv_mix_columns(self, state: list) -> list:
        result = []
        for i in range(4):
            col = [state[i], state[i + 4], state[i + 8], state[i + 12]]
            mixed = self._inv_mix_column(col)
            result.extend(mixed)
        
        reordered = [0] * 16
        for i in range(16):
            reordered[i] = result[(i % 4) * 4 + i // 4]
        return reordered

    def _mix_column(self, col: list) -> list:
        return [
            self._gf_mul(0x02, col[0]) ^ self._gf_mul(0x03, col[1]) ^ col[2] ^ col[3],
            col[0] ^ self._gf_mul(0x02, col[1]) ^ self._gf_mul(0x03, col[2]) ^ col[3],
            col[0] ^ col[1] ^ self._gf_mul(0x02, col[2]) ^ self._gf_mul(0x03, col[3]),
            self._gf_mul(0x03, col[0]) ^ col[1] ^ col[2] ^ self._gf_mul(0x02, col[3])
        ]

    def _inv_mix_column(self, col: list) -> list:
        return [
            self._gf_mul(0x0e, col[0]) ^ self._gf_mul(0x0b, col[1]) ^ self._gf_mul(0x0d, col[2]) ^ self._gf_mul(0x09, col[3]),
            self._gf_mul(0x09, col[0]) ^ self._gf_mul(0x0e, col[1]) ^ self._gf_mul(0x0b, col[2]) ^ self._gf_mul(0x0d, col[3]),
            self._gf_mul(0x0d, col[0]) ^ self._gf_mul(0x09, col[1]) ^ self._gf_mul(0x0e, col[2]) ^ self._gf_mul(0x0b, col[3]),
            self._gf_mul(0x0b, col[0]) ^ self._gf_mul(0x0d, col[1]) ^ self._gf_mul(0x09, col[2]) ^ self._gf_mul(0x0e, col[3])
        ]

    def _gf_mul(self, a: int, b: int) -> int:
        p = 0
        for _ in range(8):
            if b & 1:
                p ^= a
            hi_bit_set = a & 0x80
            a = (a << 1) & 0xFF
            if hi_bit_set:
                a ^= 0x1B
            b >>= 1
        return p

    def _get_s_box(self) -> list:
        return [
            0x63, 0x7C, 0x77, 0x7B, 0xF2, 0x6B, 0x6F, 0xC5, 0x30, 0x01, 0x67, 0x2B, 0xFE, 0xD7, 0xAB, 0x76,
            0xCA, 0x82, 0xC9, 0x7D, 0xFA, 0x59, 0x47, 0xF0, 0xAD, 0xD4, 0xA2, 0xAF, 0x9C, 0xA4, 0x72, 0xC0,
            0xB7, 0xFD, 0x93, 0x26, 0x36, 0x3F, 0xF7, 0xCC, 0x34, 0xA5, 0xE5, 0xF1, 0x71, 0xD8, 0x31, 0x15,
            0x04, 0xC7, 0x23, 0xC3, 0x18, 0x96, 0x05, 0x9A, 0x07, 0x12, 0x80, 0xE2, 0xEB, 0x27, 0xB2, 0x75,
            0x09, 0x83, 0x2C, 0x1A, 0x1B, 0x6E, 0x5A, 0xA0, 0x52, 0x3B, 0xD6, 0xB3, 0x29, 0xE3, 0x2F, 0x84,
            0x53, 0xD1, 0x00, 0xED, 0x20, 0xFC, 0xB1, 0x5B, 0x6A, 0xCB, 0xBE, 0x39, 0x4A, 0x4C, 0x58, 0xCF,
            0xD0, 0xEF, 0xAA, 0xFB, 0x43, 0x4D, 0x33, 0x85, 0x45, 0xF9, 0x02, 0x7F, 0x50, 0x3C, 0x9F, 0xA8,
            0x51, 0xA3, 0x40, 0x8F, 0x92, 0x9D, 0x38, 0xF5, 0xBC, 0xB6, 0xDA, 0x21, 0x10, 0xFF, 0xF3, 0xD2,
            0xCD, 0x0C, 0x13, 0xEC, 0x5F, 0x97, 0x44, 0x17, 0xC4, 0xA7, 0x7E, 0x3D, 0x64, 0x5D, 0x19, 0x73,
            0x60, 0x81, 0x4F, 0xDC, 0x22, 0x2A, 0x90, 0x88, 0x46, 0xEE, 0xB8, 0x14, 0xDE, 0x5E, 0x0B, 0xDB,
            0xE0, 0x32, 0x3A, 0x0A, 0x49, 0x06, 0x24, 0x5C, 0xC2, 0xD3, 0xAC, 0x62, 0x91, 0x95, 0xE4, 0x79,
            0xE7, 0xC8, 0x37, 0x6D, 0x8D, 0xD5, 0x4E, 0xA9, 0x6C, 0x56, 0xF4, 0xEA, 0x65, 0x7A, 0xAE, 0x08,
            0xBA, 0x78, 0x25, 0x2E, 0x1C, 0xA6, 0xB4, 0xC6, 0xE8, 0xDD, 0x74, 0x1F, 0x4B, 0xBD, 0x8B, 0x8A,
            0x70, 0x3E, 0xB5, 0x66, 0x48, 0x03, 0xF6, 0x0E, 0x61, 0x35, 0x57, 0xB9, 0x86, 0xC1, 0x1D, 0x9E,
            0xE1, 0xF8, 0x98, 0x11, 0x69, 0xD9, 0x8E, 0x94, 0x9B, 0x1E, 0x87, 0xE9, 0xCE, 0x55, 0x28, 0xDF,
            0x8C, 0xA1, 0x89, 0x0D, 0xBF, 0xE6, 0x42, 0x68, 0x41, 0x99, 0x2D, 0x0F, 0xB0, 0x54, 0xBB, 0x16
        ]

    def _get_inv_s_box(self) -> list:
        return [
            0x52, 0x09, 0x6A, 0xD5, 0x30, 0x36, 0xA5, 0x38, 0xBF, 0x40, 0xA3, 0x9E, 0x81, 0xF3, 0xD7, 0xFB,
            0x7C, 0xE3, 0x39, 0x82, 0x9B, 0x2F, 0xFF, 0x87, 0x34, 0x8E, 0x43, 0x44, 0xC4, 0xDE, 0xE9, 0xCB,
            0x54, 0x7B, 0x94, 0x32, 0xA6, 0xC2, 0x23, 0x3D, 0xEE, 0x4C, 0x95, 0x0B, 0x42, 0xFA, 0xC3, 0x4E,
            0x08, 0x2E, 0xA1, 0x66, 0x28, 0xD9, 0x24, 0xB2, 0x76, 0x5B, 0xA2, 0x49, 0x6D, 0x8B, 0xD1, 0x25,
            0x72, 0xF8, 0xF6, 0x64, 0x86, 0x68, 0x98, 0x16, 0xD4, 0xA4, 0x5C, 0xCC, 0x5D, 0x65, 0xB6, 0x92,
            0x6C, 0x70, 0x48, 0x50, 0xFD, 0xED, 0xB9, 0xDA, 0x5E, 0x15, 0x46, 0x57, 0xA7, 0x8D, 0x9D, 0x84,
            0x90, 0xD8, 0xAB, 0x00, 0x8C, 0xBC, 0xD3, 0x0A, 0xF7, 0xE4, 0x58, 0x05, 0xB8, 0xB3, 0x45, 0x06,
            0xD0, 0x2C, 0x1E, 0x8F, 0xCA, 0x3F, 0x0F, 0x02, 0xC1, 0xAF, 0xBD, 0x03, 0x01, 0x13, 0x8A, 0x6B,
            0x3A, 0x91, 0x11, 0x41, 0x4F, 0x67, 0xDC, 0xEA, 0x97, 0xF2, 0xCF, 0xCE, 0xF0, 0xB4, 0xE6, 0x73,
            0x96, 0xAC, 0x74, 0x22, 0xE7, 0xAD, 0x35, 0x85, 0xE2, 0xF9, 0x37, 0xE8, 0x1C, 0x75, 0xDF, 0x6E,
            0x47, 0xF1, 0x1A, 0x71, 0x1D, 0x29, 0xC5, 0x89, 0x6F, 0xB7, 0x62, 0x0E, 0xAA, 0x18, 0xBE, 0x1B,
            0xFC, 0x56, 0x3E, 0x4B, 0xC6, 0xD2, 0x79, 0x20, 0x9A, 0xDB, 0xC0, 0xFE, 0x78, 0xCD, 0x5A, 0xF4,
            0x1F, 0xDD, 0xA8, 0x33, 0x88, 0x07, 0xC7, 0x31, 0xB1, 0x12, 0x10, 0x59, 0x27, 0x80, 0xEC, 0x5F,
            0x60, 0x51, 0x7F, 0xA9, 0x19, 0xB5, 0x4A, 0x0D, 0x2D, 0xE5, 0x7A, 0x9F, 0x93, 0xC9, 0x9C, 0xEF,
            0xA0, 0xE0, 0x3B, 0x4D, 0xAE, 0x2A, 0xF5, 0xB0, 0xC8, 0xEB, 0xBB, 0x3C, 0x83, 0x53, 0x99, 0x61,
            0x17, 0x2B, 0x04, 0x7E, 0xBA, 0x77, 0xD6, 0x26, 0xE1, 0x69, 0x14, 0x63, 0x55, 0x21, 0x0C, 0x7D
        ]
