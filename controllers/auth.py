"""
Authentication Controller Module
Handles user login and registration logic. Interfaces with the database
to verify credentials and safely create new user accounts.
"""

from sqlmodel import Session, select
from models.database import engine
from models.user import User
from controllers.security import SecurityController

class AuthController:
    """
    AuthController provides methods for user login and registration, interfacing with the database to verify credentials and create new user accounts.
    """
    @staticmethod
    def login(username, password):
        """
        Authenticates a user against the database.
        
        Args:
            username: The plain text username provided by the user.
            password: The plain text password attempt.
            
        Returns:
            A tuple containing (user_id, username) if successful.
            Returns (None, None) if the credentials are invalid.
        """
        with Session(engine) as session:
            # Attempt to find the user by username
            user = session.exec(select(User).where(User.username == username)).first()
            # If a user is found, verify the provided password against the stored hash
            if user and SecurityController.check_pw(password, user.password_hash):
                return user.id, user.username
            return None, None

    @staticmethod
    def register(username, password):
        """
        Registers a new user in the database.
        
        Args:
            username: The desired username.
            password: The desired plain text password.
            
        Returns:
            A tuple containing a boolean (success status) and a feedback message.
        """
        # Ensure username and password are not empty
        if not username or not password:
            return False, 'Name and Password cant be empty!'

        with Session(engine) as session:
            # Check if the username is already taken
            if session.exec(select(User).where(User.username == username)).first():
                return False, 'Name already taken!'
            # If the username is available, create a new user with a hashed password and save it to the database
            new_user = User(username=username, password_hash=SecurityController.hash_pw(password))
            
            session.add(new_user)
            session.commit()
            return True, 'Success!'