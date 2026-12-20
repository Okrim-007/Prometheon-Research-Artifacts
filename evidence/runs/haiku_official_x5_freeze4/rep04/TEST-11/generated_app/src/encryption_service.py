import getpass
from src.crypto import generate_salt, generate_iv, derive_key, encrypt_data, decrypt_data
from src.database import Database
from src.fileops import read_file, write_file, get_output_path

class EncryptionService:
    def __init__(self, db_path=None):
        self.db = Database(db_path)

    def encrypt_file(self, file_path, password):
        plaintext = read_file(file_path)
        salt = generate_salt()
        iv = generate_iv()
        key = derive_key(password, salt)
        ciphertext, tag = encrypt_data(plaintext, key, iv)
        
        key_id = self.db.store_encryption_key(salt)
        file_id = self.db.store_encrypted_file(
            Path(file_path).name,
            iv,
            tag,
            ciphertext
        )
        
        output_path = get_output_path(file_path, '.encrypted')
        write_file(output_path, file_id.encode())
        
        return file_id, key_id, output_path

    def decrypt_file(self, file_id, password):
        encrypted_file = self.db.retrieve_encrypted_file(file_id)
        if not encrypted_file:
            raise ValueError(f"File not found: {file_id}")
        
        original_filename, iv, tag, ciphertext = encrypted_file
        
        plaintext = decrypt_data(ciphertext, password, iv, tag)
        self.db.log_decryption_event(file_id)
        
        return plaintext, original_filename

    def close(self):
        self.db.close()

def encrypt_file(file_path, password=None):
    if password is None:
        password = getpass.getpass("Enter encryption password: ")
    service = EncryptionService()
    try:
        file_id, key_id, output_path = service.encrypt_file(file_path, password)
        return file_id, key_id, output_path
    finally:
        service.close()

def decrypt_file(file_id, password=None):
    if password is None:
        password = getpass.getpass("Enter decryption password: ")
    service = EncryptionService()
    try:
        plaintext, original_filename = service.decrypt_file(file_id, password)
        return plaintext, original_filename
    finally:
        service.close()
