"""
Integration Tests Module
Contains tests covering the complete flows of the application, validating
the interaction from the controller mapping down to the database models and services.
"""
import pytest
from sqlmodel import select
from models.user import User
from models.vault import VaultEntry
from controllers.auth import AuthController
from controllers.vault_manager import VaultController
from controllers.security import SecurityController

def test_user_registration_flow(session):
    """
    Test 1: User Registration Flow
    Test that the registration controller accepts valid user data, hashes the master 
    password, and saves the user in the database. Assert that a success response 
    is returned and the user exists in the database with a hashed password.
    """
    # Register a new user through the full auth flow.
    success, message = AuthController.register("testuser", "supersecret")
    
    # The controller should confirm the account was created.
    assert success is True
    assert message == 'Success!'
    
    # The user must be persisted with a hashed password.
    user = session.exec(select(User).where(User.username == "testuser")).first()
    assert user is not None
    assert user.username == "testuser"
    assert user.password_hash != "supersecret"
    assert SecurityController.check_pw("supersecret", user.password_hash) is True


def test_create_and_encrypt_password_entry(session):
    """
    Test 2: Create and Encrypt Password Entry
    Test that an authenticated user can submit a new password entry for a website. 
    Assert that the entry is processed by the encryption service and stored securely 
    in the database. Verify the database row actually contains the encrypted string 
    and not the plaintext.
    """
    # Create an authenticated user before adding a vault entry.
    AuthController.register("testuser2", "supersecret")
    user_id, _ = AuthController.login("testuser2", "supersecret")
    assert user_id is not None
    
    # Store a new credential through the vault controller.
    success, message = VaultController.add_entry(
        user_id=user_id, 
        website="example.com", 
        login_name="my_email@example.com", 
        plain_password="myplaintextpassword",
        icon="globe"
    )
    
    # The save operation should succeed.
    assert success is True
    assert message == 'Saved!'
    
    # The database should contain only encrypted password data.
    entry = session.exec(select(VaultEntry).where(VaultEntry.website == "example.com")).first()
    assert entry is not None
    assert entry.user_id == user_id
    assert entry.login_name == "my_email@example.com"
    assert entry.password_encrypted != "myplaintextpassword"
    assert SecurityController.decrypt(entry.password_encrypted) == "myplaintextpassword"


def test_fetch_and_decrypt_password_list(session):
    """
    Test 3: Fetch and Decrypt Password List
    Test that a user can fetch their stored password entries. Assert that the retrieval 
    system fetches the correct rows from the database, decrypts them via the decryption 
    service, and returns the plaintext to the controller. Ensure no entries from other 
    users are returned.
    """
    # Set up two separate users so we can verify data isolation.
    AuthController.register("user_a", "pass_a")
    user_a_id, _ = AuthController.login("user_a", "pass_a")
    
    AuthController.register("user_b", "pass_b")
    user_b_id, _ = AuthController.login("user_b", "pass_b")
    
    # User A gets two saved credentials.
    VaultController.add_entry(user_a_id, "siteA.com", "loginA", "secretA", "")
    VaultController.add_entry(user_a_id, "siteB.com", "loginB", "secretB", "")
    
    # User B gets one credential that should not leak into User A's results.
    VaultController.add_entry(user_b_id, "siteC.com", "loginC", "secretC", "")

    # Fetch User A's vault entries.
    entries_a = VaultController.get_entries(user_a_id)

    # Only User A's entries should be returned.
    assert len(entries_a) == 2
    
    # Confirm the returned websites belong to User A.
    websites_a = [e['website'] for e in entries_a]
    assert "siteA.com" in websites_a
    assert "siteB.com" in websites_a
    assert "siteC.com" not in websites_a
    
    # Returned passwords should be decrypted for the caller.
    site_a_entry = next(e for e in entries_a if e['website'] == "siteA.com")
    assert site_a_entry['password'] == "secretA"
    
    site_b_entry = next(e for e in entries_a if e['website'] == "siteB.com")
    assert site_b_entry['password'] == "secretB"
    
    # User B should still only see their own record.
    entries_b = VaultController.get_entries(user_b_id)
    assert len(entries_b) == 1
    assert entries_b[0]['website'] == "siteC.com"
    assert entries_b[0]['password'] == "secretC"