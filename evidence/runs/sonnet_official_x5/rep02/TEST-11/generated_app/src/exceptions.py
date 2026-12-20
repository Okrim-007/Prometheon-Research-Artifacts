class EncryptionError(Exception):
    """Raised when encryption operation fails"""
    pass


class DecryptionError(Exception):
    """Raised when decryption operation fails"""
    pass


class FileHandlerError(Exception):
    """Raised when file handling operation fails"""
    pass
