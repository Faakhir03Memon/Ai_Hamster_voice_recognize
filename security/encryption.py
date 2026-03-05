import os
from cryptography.fernet import Fernet
from core.config import BASE_DIR

KEY_FILE = BASE_DIR / "core" / ".secret.key"

class EncryptionManager:
    @staticmethod
    def get_key():
        if not os.path.exists(KEY_FILE):
            key = Fernet.generate_key()
            with open(KEY_FILE, "wb") as f:
                f.write(key)
        else:
            with open(KEY_FILE, "rb") as f:
                key = f.read()
        return key

    @staticmethod
    def encrypt_data(data: bytes) -> bytes:
        fernet = Fernet(EncryptionManager.get_key())
        return fernet.encrypt(data)

    @staticmethod
    def decrypt_data(token: bytes) -> bytes:
        fernet = Fernet(EncryptionManager.get_key())
        return fernet.decrypt(token)
