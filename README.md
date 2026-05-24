# VaultPy 2.0 Password Manager
 
![alt text](docs/Screenshot-Overview.png)
 
This project demonstrates the development of a secure browser based application using NiceGUI. It focuses on clean architecture, secure data handling, cryptography and database integration via an ORM.
 
It aims to:
* Apply advanced Python concepts in a web based application
* Demonstrate secure password handling (hashing and encryption)
* Implement a clear layered architecture using the MVC pattern
* Produce clean and maintainable code
* Support teamwork and professional documentation
 
## Application Requirements
 
### Problem
Managing multiple passwords securely is difficult. Reusing passwords or storing them in plain text files leads to major security risks.
 
### Scenario
The application allows users to:
* Register and log in securely using a master password
* Store website credentials in an encrypted vault
* Automatically generate strong passwords
* Copy passwords directly to the clipboard
* Edit or delete existing vault entries
 
## User Stories
 
### 1. User Authentication
As a user, I want to register and log in so that my password vault is private and secure.
* Inputs: username, master password
* Outputs: redirect to vault or authentication failure.

### 2. View Vault
As an authenticated user, I want to see a list of all my saved credentials.
* Inputs: user session
* Outputs: list of decrypted vault entries
 
### 3. Add and Manage Entries
As a user, I want to add new login details, edit existing ones, or delete them if no longer needed.
* Inputs: website, login name, password, icon
* Outputs: updated vault list
 
### 4. Generate Passwords
As a user, I want the app to generate a strong, random password for me when creating a new entry.
* Inputs: button click
* Outputs: secure random string

## Use Cases
 ![alt text](<docs/Use Case Diagram.png>)

### Main Use Cases
* Register (Unauthenticated User)
* Login (Unauthenticated User)
* View vault (Authenticated user)
* Add Credentials (Authenticated user)
* Edit credentials (Authenticated user) 
* Delete credentials (Authenticated user)

### Actors
* Unauthenticated User
* Authenticated user

## Wireframes
![alt text](docs/Wireframes.png)

## Architecture
![alt text](docs/Architecture.png)

### Layers
**Presentation layer:** This is the user interface built with NiceGUI (e.g. login_view.py, vault_view.py). It shows pages in the browser and handles user input.

**Application layer:** This is the main logic of the app (auth.py, vault_manager.py, security.py). It takes care of things like logging in, managing vault entries, hashing passwords, encrypting data, and connecting the UI with the database. Keeping this separate from the UI makes the code cleaner.

**Domain model:** SQLModel entities (User, VaultEntry) mapping Python classes to core database structures.

**Data / persistence layer:** This part handles storing and loading data. It uses SQLite and SQLModel (files like database.py, user.py, vault.py). SQLite is a simple, file-based database that works well for small Python projects.
 
### Design Decisions
* MVC Pattern (Model View Controller): The application follows the MVC pattern. This separates the graphical user interface, the business logic, and the database access. This makes the code much easier to read, maintain, and extend.
* SQLModel: Used as the primary ORM because it was recommended in class.
* NiceGUI: Used as the frontend because it was recommended in class. It is a Python framework for building web interfaces entirely in Python without web technologies.
 
### Security Implementation
* Password Hashing: Master passwords are never saved in plain text. We use bcrypt to hash and salt them before storing them in the database.
* Data Encryption: The passwords inside the vault are encrypted using the cryptography library (Fernet).
* Key Management: The secret.key used for Fernet encryption is automatically generated on the first application run and stored locally. It is required to decrypt the vault entries.
 
## Database and ORM
![alt text](<docs/ER Diagram.png>)
The application uses SQLModel to map domain objects to a local SQLite database.
 
### Entities
* User
* VaultEntry
 
### Relationships
* One User can have many VaultEntry records.
* Each VaultEntry is linked to a specific User via a foreign key.
 
## Project Requirements
 
### 1. Browser based App (NiceGUI)
The application interacts with the user via the browser. Users can log in, view their vault in a clean UI, and manage their secrets. The browser acts as a thin client while the UI state and business logic run on the server side NiceGUI app.
 
### 2. Data Validation
To keep the data clean and prevent errors, the application uses these simple but effective checks before saving anything:
* **Empty Field Checks**: Before interacting with the database, the application logic (controllers) verifies that no required fields (like website, username, or password) are left blank. If they are, it stops and shows a warning message like "Fill out all fields!".
* **Unique Usernames**: The database schema itself is configured to require unique usernames. This permanently prevents two accounts from trying to claim the exact same name.

### 3. Database Management (SQLModel)
All relevant data is managed via SQLModel. We store user accounts and encrypted vault entries in a SQLite database.

## Implementation
 
### Technology
* Python 3.XX
* NiceGUI
* SQLModel
* pytest
* bcrypt
* cryptography

### Libraries Used
* NiceGUI - UI Framework
* SQLModel - ORM
* pytest - testing
* bcrypt - hashing
* cryptography - encryption / decription

 
## Repository Structure

```
PasswordManager-2.0/
├── controllers/          # Application logic
│   ├── auth.py
│   ├── security.py
│   └── vault_manager.py
├── models/               # Database models
│   ├── database.py
│   ├── user.py
│   └── vault.py
├── test/                # Test suites
│   ├── conftest.py
│   ├── db_test.py
│   ├── test_integration.py
│   └── unit_test.py
├── views/                # Frontend UI components (NiceGUI)
│   ├── login_view.py
│   └── vault_view.py
├── main.py               # Application entry point
├── requirements.txt      # Project dependencies
└── README.md             # Project documentation
```

## How to run

### Project Setup
Python 3.XX is required.

Create and activate a virtual environment:
macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```
Windows:
```bash
python -m venv .venv
.venv\Scripts\Activate
  ```

Install the dependencies:
```bash
pip install -r requirements.txt
```

### Launch
Start the NiceGUI app:
```bash
python main.py
```

Open the URL printed in the console, usually `http://localhost:8080`.

### Usage
1. Open the login page and either register a new account or log in with an existing one.
2. After signing in, view all saved credentials on the vault page.
3. Add a new entry by entering the website, user name, password, and an optional icon.
4. Generate a strong password with the password generator button if needed.
5. Copy, edit, or delete existing entries from the vault list.
6. Use the logout button to end the session and return to the login page.

![alt text](docs/Screenshot-Login.png)
![alt text](docs/Screenshot-EditPW.png)

## Testing
Test mix:

Overall: 12 tests
* 6 Unit tests
* 3 DB tests
* 3 Integration tests

Execute with:
```bash
PYTHONPATH=. pytest
```
 
### Test Cases
<details>
<summary><strong>TC_001: Verify encryption of a plaintext password</strong></summary>

- **Preconditions**: SecurityController is accessible
- **Test steps**:
  1. Call encrypt function with a plaintext password
  2. Check if the output differs from the original password
  3. Check if the output is not empty
- **Test data/input**: Password: SecretPassword123!
- **Expected result**: Encrypted string is returned and does not match the plaintext
- **Actual result**: Encrypted string is returned and does not match the plaintext
- **Status**: Pass
- **Comments**: Unit test - test_encrypt
</details>

<details>
<summary><strong>TC_002: Verify decryption of an encrypted password</strong></summary>

- **Preconditions**: SecurityController is accessible
- **Test steps**:
  1. Encrypt a plaintext password
  2. Call decrypt function on the encrypted string
  3. Compare decrypted result with the original password
- **Test data/input**: Password: AnotherSecret
- **Expected result**: Decrypted string exactly matches the original plaintext password
- **Actual result**: Decrypted string exactly matches the original plaintext password
- **Status**: Pass
- **Comments**: Unit test - test_decrypt
</details>

<details>
<summary><strong>TC_003: Verify password hashing functionality</strong></summary>

- **Preconditions**: SecurityController is accessible
- **Test steps**:
  1. Call hash_pw function with a plaintext password
  2. Compare the resulting hash with the plaintext
- **Test data/input**: Password: MySuperPassword
- **Expected result**: Hash is generated and does not match the plaintext password
- **Actual result**: Hash is generated and does not match the plaintext password
- **Status**: Pass
- **Comments**: Unit test - test_hash_pw
</details>

<details>
<summary><strong>TC_004: Verify password check functionality</strong></summary>

- **Preconditions**: SecurityController is accessible
- **Test steps**:
  1. Generate a hash for a valid password
  2. Call check_pw using the correct password and the hash
  3. Call check_pw using an incorrect password and the hash
- **Test data/input**: Correct password: TestPassword123, Incorrect password: WrongPassword
- **Expected result**: Returns True for the correct password and False for the incorrect password
- **Actual result**: Returns True for the correct password and False for the incorrect password
- **Status**: Pass
- **Comments**: Unit test - test_check_pw
</details>

<details>
<summary><strong>TC_005: Verify validation for adding entry with empty inputs</strong></summary>

- **Preconditions**: VaultController is accessible
- **Test steps**:
  1. Call add_entry function with empty strings for required fields
  2. Check the returned success status and message
- **Test data/input**: user_id: 1, website: empty, login_name: empty, plain_password: empty, icon: empty
- **Expected result**: Success is False and message is Fill out all fields!
- **Actual result**: Success is False and message is Fill out all fields!
- **Status**: Pass
- **Comments**: Unit test - test_add_entry_empty_input
</details>

<details>
<summary><strong>TC_006: Verify validation for updating entry with empty inputs</strong></summary>

- **Preconditions**: VaultController is accessible
- **Test steps**:
  1. Call update_entry function with empty strings for required fields
  2. Check the returned success status and message
- **Test data/input**: entry_id: 1, website: empty, login_name: empty, plain_password: empty, icon: empty
- **Expected result**: Success is False and message is Fill out all fields!
- **Actual result**: Success is False and message is Fill out all fields!
- **Status**: Pass
- **Comments**: Unit test - test_update_entry_empty_input
</details>

<details>
<summary><strong>TC_007: Verify saving a new password entry to the database</strong></summary>

- **Preconditions**: Database session is active
- **Test steps**:
  1. Create a new VaultEntry object
  2. Add and commit the entry to the database session
  3. Load the entry from the database using its ID
  4. Compare loaded fields with original input
- **Test data/input**: user_id: 1, website: example.ch, login_name: max.mustermann, password_encrypted: geheimes_passwort
- **Expected result**: Saved entry is retrieved successfully and all fields match the input data
- **Actual result**: Saved entry is retrieved successfully and all fields match the input data
- **Status**: Pass
- **Comments**: DB test - test_save_password
</details>

<details>
<summary><strong>TC_008: Verify updating an existing password entry in the database</strong></summary>

- **Preconditions**: Database session is active and an entry exists
- **Test steps**:
  1. Create and commit an initial VaultEntry
  2. Change the password_encrypted field of the entry
  3. Commit the session
  4. Reload the entry from the database and verify the change
- **Test data/input**: Initial password: geheimes_passwort, New password: new_secret_password
- **Expected result**: Updated entry is retrieved and contains the new encrypted password
- **Actual result**: Updated entry is retrieved and contains the new encrypted password
- **Status**: Pass
- **Comments**: DB test - test_edit_password
</details>

<details>
<summary><strong>TC_009: Verify deleting a password entry from the database</strong></summary>

- **Preconditions**: Database session is active and an entry exists
- **Test steps**:
  1. Create and commit a VaultEntry
  2. Delete the entry from the session and commit
  3. Attempt to load the entry using its ID
- **Test data/input**: website: delete.ch, login_name: delete_user, password_encrypted: pw
- **Expected result**: Database query for the deleted entry returns None
- **Actual result**: Database query for the deleted entry returns None
- **Status**: Pass
- **Comments**: DB test - test_delete_password
</details>

<details>
<summary><strong>TC_010: Verify complete user registration flow</strong></summary>

- **Preconditions**: AuthController and Database session are active
- **Test steps**:
  1. Call AuthController register function with new user credentials
  2. Verify the success status and message
  3. Query the database for the new user
  4. Verify the stored password is a hash and matches via SecurityController
- **Test data/input**: Username: testuser, Password: supersecret
- **Expected result**: Registration succeeds, user is saved in DB, and password is securely hashed
- **Actual result**: Registration succeeds, user is saved in DB, and password is securely hashed
- **Status**: Pass
- **Comments**: Integration test - test_user_registration_flow
</details>

<details>
<summary><strong>TC_011: Verify creating and encrypting a password entry flow</strong></summary>

- **Preconditions**: User is registered and logged in
- **Test steps**:
  1. Register and login a user to get user_id
  2. Call VaultController add_entry with website and plaintext password
  3. Query the database for the new VaultEntry
  4. Verify the stored password is encrypted and can be decrypted to the plaintext
- **Test data/input**: Username: testuser2, Website: example.com, login_name: my_email@example.com, plain_password: myplaintextpassword
- **Expected result**: Entry is saved successfully and database stores the password in encrypted format
- **Actual result**: Entry is saved successfully and database stores the password in encrypted format
- **Status**: Pass
- **Comments**: Integration test - test_create_and_encrypt_password_entry
</details>

<details>
<summary><strong>TC_012: Verify fetching and decrypting password lists for specific users</strong></summary>

- **Preconditions**: Multiple users exist with stored vault entries
- **Test steps**:
  1. Register and login User A and User B
  2. Add two entries for User A and one entry for User B
  3. Fetch entries for User A and verify count and decrypted passwords
  4. Fetch entries for User B and verify count and correct isolation
- **Test data/input**: User A: siteA.com, siteB.com. User B: siteC.com
- **Expected result**: User A receives exactly 2 decrypted entries, User B receives exactly 1 decrypted entry, no crossover
- **Actual result**: User A receives exactly 2 decrypted entries, User B receives exactly 1 decrypted entry, no crossover
- **Status**: Pass
- **Comments**: Integration test - test_fetch_and_decrypt_password_list
</details>

## 👥 Team & Contributions

| Name | Contribution |
| --- | --- |
| Robin Laimbacher | UI, Logic, documentation & presentation |
| Remo Hilff | Database, Logic, design & presentation |
| Theo Schneider | Testing, Logic, documentation & presentation|
