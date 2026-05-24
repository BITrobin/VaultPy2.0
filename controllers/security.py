"""
Security Controller Module
Provides password hashing, verification, generation, and encryption/decryption of sensitive data
"""
import bcrypt
import random
import string
import os
from cryptography.fernet import Fernet

# File name for encryption key
KEY_FILE = "secret.key"

# Check if the key file exists, if not generate a new key
if not os.path.exists(KEY_FILE):
    key = Fernet.generate_key()
    with open(KEY_FILE, "wb") as key_file:
        key_file.write(key)

# Load the key from the file
with open(KEY_FILE, "rb") as key_file:
    FERNET_KEY = key_file.read()


class SecurityController:
    """
        SecurityController provides methods for password hashing, verification, generation, and encryption/decryption of sensitive data.
    """
    @staticmethod
    def hash_pw(password: str):
        """
        Creates a secure, one-way hash of a password using bcrypt.
        Used for storing the user's master password in the database.
        
        Args:
            password: The plain text password.
            
        Returns:
            The utf-8 decoded string representation of the hashed password and salt.
        """
        return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

    @staticmethod
    def check_pw(password: str, hashed_password: str) -> bool:
        """
        Verifies a plain text password against a stored bcrypt hash.
        
        Args:
            password: The plain text password attempt.
            hashed_password: The stored hash retrieved from the database.
            
        Returns:
            True if the password matches the hash, False otherwise.        
        """
        return bcrypt.checkpw(password.encode('utf-8'), hashed_password.encode('utf-8'))

    @staticmethod
    def generate_password(length=12):
        """
        Generates a random password.
        
        Args:
            length: The desired number of characters (default is 12).
            
        Returns:
            A random string containing letters, digits, and special characters.
        """
        characters = string.ascii_letters + string.digits + "!@#$%^&*"
        return ''.join(random.choices(characters, k=length))

    @staticmethod
    def encrypt(plain_text: str):
        """
        Encrypts sensitive data using Fernet symmetric encryption.
        
        args:
            plain_text: The unencrypted string to be secured.
            
        Returns:
            The encrypted string, encoded in utf-8 for storage or transmission.
            
            """
        return Fernet(FERNET_KEY).encrypt(plain_text.encode('utf-8')).decode('utf-8')

    @staticmethod
    def decrypt(encrypted_text: str):
        """
        Decrypts previously encrypted data back into plain text.
        
        Args:
            encrypted_text: The encrypted string to be decrypted.
            
        Returns:
            The decrypted, readable plain text string.
        """
        return Fernet(FERNET_KEY).decrypt(encrypted_text.encode('utf-8')).decode('utf-8')