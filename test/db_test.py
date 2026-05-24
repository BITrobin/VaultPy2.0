"""
Database Tests Module
Contains tests for database operations related to the VaultEntry model,
verifying that basic CRUD (Create, Read, Update, Delete) operations
work correctly with the database session.
"""
from models.vault import VaultEntry

def test_save_password(session):
    """
    Test saving a new password entry to the database.
    It verifies that a new entry can be committed and subsequently loaded
    with the exact same data.
    """
    # Create a new password entry
    new_entry = VaultEntry(
        user_id=1,
        website="example.ch",
        login_name="max.mustermann",
        password_encrypted="geheimes_passwort"
    )
    
    # Save to database
    session.add(new_entry)
    session.commit()
    
    # Load the entry from database to verify
    saved_entry = session.get(VaultEntry, new_entry.id)
    assert saved_entry.website == new_entry.website
    assert saved_entry.login_name == new_entry.login_name
    assert saved_entry.password_encrypted == new_entry.password_encrypted

def test_edit_password(session):
    """
    Test updating an existing password entry in the database.
    It verifies that changes to an entry are successfully committed 
    and persisted in the database.
    """
    # Create an initial entry
    entry = VaultEntry(
        user_id=1,
        website="example.ch",
        login_name="max.mustermann",
        password_encrypted="geheimes_passwort"
    )
    session.add(entry)
    session.commit()
    
    # Edit the password
    entry.password_encrypted = "new_secret_password"
    session.commit()
    
    # Reload from database and verify
    updated_entry = session.get(VaultEntry, entry.id)
    assert updated_entry.password_encrypted == "new_secret_password"

def test_delete_password(session):
    """
    Test deleting a password entry from the database.
    It verifies that an entry removed from the session and committed
    can no longer be retrieved from the database.
    """
    # Create an initial entry
    entry = VaultEntry(
        user_id=1,
        website="delete.ch",
        login_name="delete_user",
        password_encrypted="pw"
    )
    session.add(entry)
    session.commit()
    entry_id = entry.id
    
    # Delete the entry
    session.delete(entry)
    session.commit()
    
    # Verify the entry is removed
    deleted_entry = session.get(VaultEntry, entry_id)
    assert deleted_entry is None