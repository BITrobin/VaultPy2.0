"""
Vault Manager Controller
Handles all CRUD (Create, Read, Update, Delete) operations for the password vault.
Interfaces with the database via SQLModel and ensures all passwords are 
encrypted/decrypted in transit using the SecurityController.
"""

from sqlmodel import Session, select
from models.database import engine
from models.vault import VaultEntry
from controllers.security import SecurityController

class VaultController:
    """
    Provides static methods to manage vault entries.
    All database sessions are handled locally within each method using context managers
    to ensure connections are safely closed after the operation completes.
    """

    @staticmethod
    def get_entries(user_id):
        """
        Retrieves all saved credentials for a specific user.
        
        Args:
            user_id: The primary key of the currently logged-in user.
            
        Returns:
            A list of dictionaries containing the vault data. The password
            is decrypted back to plain text before being returned to the UI.
        """

        with Session(engine) as session:
            # Query the database for all vault entries with the user_id
            entries = session.exec(select(VaultEntry).where(VaultEntry.user_id == user_id)).all()
            result = []
            for e in entries:
                result.append({
                    'id': e.id,
                    'website': e.website,
                    'login_name': e.login_name,
                    #decrypt the password before sending it to the UI for display or copying
                    'password': SecurityController.decrypt(e.password_encrypted),
                    'icon': e.icon
                })
            return result

    @staticmethod
    def add_entry(user_id, website, login_name, plain_password, icon):
        """
        Creates a new vault entry and saves it to the database.
        
        Args:
            user_id: The ID of the user creating the entry.
            website: The target application/website.
            login_name: The username/email used for login.
            plain_password: The unencrypted password to be saved.
            icon: The icon string for UI display.
            
        Returns:
            A tuple containing a boolean (success status) and a message string.
        """
        # validation to ensure all fields are filled
        if not website or not login_name or not plain_password:
            return False, 'Fill out all fields!'

        with Session(engine) as session:
            new_entry = VaultEntry(
                user_id=user_id,
                website=website,
                login_name=login_name,
                password_encrypted=SecurityController.encrypt(plain_password),
                icon=icon
            )
            session.add(new_entry)
            session.commit()
            return True, 'Saved!'

    @staticmethod
    def update_entry(entry_id, website, login_name, plain_password, icon):
        """
        Updates an existing vault entry in the database.

        Args:
            entry_id: The ID of the entry to update.
            website: The updated website name.
            login_name: The updated username/email.
            plain_password: The updated unencrypted password.
            icon: The updated icon string for UI display.

        Returns:
            A boolean indicating whether the update was successful.
        """
        if not website or not login_name or not plain_password:
            return False, 'Fill out all fields!'
        
        with Session(engine) as session:
            entry = session.get(VaultEntry, entry_id)
            if entry:
                entry.website = website
                entry.login_name = login_name
                entry.icon = icon
                # Encrypt the edited password before saving it to the database
                entry.password_encrypted = SecurityController.encrypt(plain_password)
                session.add(entry)
                session.commit()
                return True, 'Entry updated successfully!'
        return False, 'Update failed!'

    @staticmethod
    def delete_entry(entry_id):
        """
        Deletes a vault entry from the database.
        
        Args:
            entry_id: The primary key of the entry to delete.
            
        Returns:
            True if the entry was found and deleted, False otherwise.
        """
        with Session(engine) as session:
            entry = session.get(VaultEntry, entry_id)
            if entry:
                session.delete(entry)
                session.commit()
                return True
        return False