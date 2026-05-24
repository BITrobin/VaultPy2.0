"""
Unit Tests Module
Contains tests for the individual components of the application,
such as the SecurityController (encryption, decryption, hashing)
and basic validation logic in VaultController.
"""
from controllers.security import SecurityController
from controllers.vault_manager import VaultController

def test_encrypt():
    """
    Test the encryption functionality.
    It verifies that a plaintext password is successfully transformed 
    into a non-empty string that differs from the original plaintext.
    """
    password = "SecretPassword123!"
    
    # encrypt it
    encrypted = SecurityController.encrypt(password)
    
    # check if it is no longer the same as before
    assert encrypted != password
    assert len(encrypted) > 0

def test_decrypt():
    """
    Test the decryption functionality.
    It verifies that encrypting and subsequently decrypting a password 
    returns the original plaintext.
    """
    original_password = "AnotherSecret"
    
    # encrypt it
    encrypted = SecurityController.encrypt(original_password)
    
    # decrypt it
    decrypted = SecurityController.decrypt(encrypted)
    
    # The original password must come out again
    assert decrypted == original_password

def test_hash_pw():
    """
    Test the password hashing functionality.
    It verifies that a plaintext password is put through a one-way hash
    and the resulting hash does not match the plaintext.
    """
    password = "MySuperPassword"
    
    # Hash the password
    hashed = SecurityController.hash_pw(password)
    
    # The hash must not be equal to the normal password
    assert hashed != password

def test_check_pw():
    """
    Test the password verification functionality.
    It verifies that a correct password matches its corresponding hash,
    and an incorrect password does not match the hash.
    """
    password = "TestPassword123"
    
    # create the hash
    hashed = SecurityController.hash_pw(password)
    
    # check if check_pw returns "True" when we check the correct password
    is_correct = SecurityController.check_pw(password, hashed)
    assert is_correct == True
    
    # And check if it returns "False" for a wrong password
    is_wrong = SecurityController.check_pw("WrongPassword", hashed)
    assert is_wrong == False

def test_add_entry_empty_input():
    """
    Test validation when adding a new vault entry.
    It verifies that attempting to add an entry with missing fields 
    fails and returns the correct error message.
    """
    # try to create an entry with empty fields
    success, message = VaultController.add_entry(user_id=1, website="", login_name="", plain_password="", icon="")
    
    # Add Entry must not be successful
    assert success == False
    assert message == "Fill out all fields!"

def test_update_entry_empty_input():
    """
    Test validation when updating an existing vault entry.
    It verifies that attempting to update an entry with missing fields 
    fails and returns the correct error message.
    """
    # try to update an entry with empty fields
    success, message = VaultController.update_entry(entry_id=1, website="", login_name="", plain_password="", icon="")
    
    # Update Entry must not be successful
    assert success == False
    assert message == "Fill out all fields!"