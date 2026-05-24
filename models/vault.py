"""
Vault Model Definition
Defines the database schema for storing user credentials using SQLModel.
"""
from sqlmodel import SQLModel, Field
from typing import Optional

class VaultEntry(SQLModel, table=True):
    """
    Represents a single credential entry in the vault.

    Attributes:
        id: Primary key, auto-generated integer.
        user_id: Foreign key linking this entry to a User account.
        website: The target website name.
        login_name: The username or email for said website.
        password_encrypted: The securely encrypted password string.
        icon: Optional Icon for the website, stored as a string.
    """
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id")
    website: str
    login_name: str
    password_encrypted: str
    icon: str = "" 