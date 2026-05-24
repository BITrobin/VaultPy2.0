"""
Database Core Module
This module initializes the database connection and provides a function to create the necessary tables.
It uses SQLModel to define the database schema and manage interactions with the SQLite database.
"""
from sqlmodel import SQLModel, create_engine

# Importing the models to ensure they are registered with SQLModel's metadata
engine = create_engine("sqlite:///Database.db", echo=False)

def init_db():
    """
    Initializes the database by creating all tables defined in the models.
    This function has to be called at the start of the application to ensure the database is set up correctly.
    """
    SQLModel.metadata.create_all(engine)