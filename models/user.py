"""
User Model Definition
Defines the database schema for application users and their authentication data.
"""
from sqlmodel import SQLModel, Field
from typing import Optional

class User(SQLModel, table=True):
    """
    Represents a registered user in the system.
    Maps to the 'user' table in the SQLite database.
    
    Attributes:
        id: Primary key, auto-generated integer unique to each user.
        username: The unique identifier chosen by the user for login.
        password_hash: The hashed password.
    """
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(unique=True)
    password_hash: str
