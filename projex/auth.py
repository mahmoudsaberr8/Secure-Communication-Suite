"""
Authentication Module: User Authentication and Authorization

This module provides user authentication functionality for registering and logging in users.
It handles user credential management including password hashing and verification.

Functions:
    - hash_password(password): Hashes a password using SHA-256
    - register_user(username, password): Registers a new user account
    - login_user(username, password): Authenticates a user and grants access
"""

import hashlib
import json
import os
from Crypto.PublicKey import RSA

# Default filename for user storage
USERS_FILE = "users.json"

# Default directory for RSA keys
KEYS_DIRECTORY = "keys"


def hash_password(password):
    """
    Hash a password using SHA-256.
    
    This function takes a plaintext password and returns its SHA-256 hash.
    SHA-256 is a cryptographic hash function that produces a fixed-size output.
    
    Args:
        password (str): The plaintext password to hash
    
    Returns:
        str: The SHA-256 hash of the password in hexadecimal format
    
    Raises:
        TypeError: If password is not a string
    """
    # Validate input type
    if not isinstance(password, str):
        raise TypeError(f"Password must be string, not {type(password).__name__}")
    
    # Convert password to bytes and apply SHA-256 hashing
    password_bytes = password.encode('utf-8')
    hashed = hashlib.sha256(password_bytes).hexdigest()
    
    return hashed


def load_users():
    """
    Load all users from the JSON file.
    
    This function reads the users.json file and returns a dictionary of users.
    If the file doesn't exist, it returns an empty dictionary.
    
    Returns:
        dict: Dictionary with usernames as keys and hashed passwords as values
    
    Raises:
        IOError: If file cannot be read
    """
    try:
        # Check if users file exists
        if not os.path.exists(USERS_FILE):
            return {}
        
        # Read and parse the JSON file
        with open(USERS_FILE, 'r') as f:
            users = json.load(f)
        return users
    except json.JSONDecodeError as e:
        raise IOError(f"Error parsing users file: {str(e)}")
    except IOError as e:
        raise IOError(f"Error reading users file: {str(e)}")


def save_users(users):
    """
    Save users to the JSON file.
    
    This function writes the users dictionary to users.json in a formatted way.
    
    Args:
        users (dict): Dictionary of users to save
    
    Returns:
        None
    
    Raises:
        IOError: If file cannot be written
    """
    try:
        # Write users to file in formatted JSON
        with open(USERS_FILE, 'w') as f:
            json.dump(users, f, indent=4)
    except IOError as e:
        raise IOError(f"Error writing users file: {str(e)}")


def ensure_keys_directory():
    """
    Ensure the keys directory exists.
    
    Creates the keys/ directory if it doesn't exist.
    
    Returns:
        None
    """
    if not os.path.exists(KEYS_DIRECTORY):
        os.makedirs(KEYS_DIRECTORY)


def generate_user_rsa_keys(username):
    """
    Generate and store RSA key pair for a user.
    
    Generates a 2048-bit RSA key pair and saves it in PEM format.
    Private key: keys/username_private.pem
    Public key: keys/username_public.pem
    
    Args:
        username (str): The username
    
    Returns:
        None
    
    Raises:
        IOError: If keys cannot be written
        RuntimeError: If key generation fails
    """
    try:
        # Ensure keys directory exists
        ensure_keys_directory()
        
        # Get file paths
        private_key_path = os.path.join(KEYS_DIRECTORY, f"{username}_private.pem")
        public_key_path = os.path.join(KEYS_DIRECTORY, f"{username}_public.pem")

        # Keep user keys persistent: generate once, then reuse.
        if os.path.exists(private_key_path) and os.path.exists(public_key_path):
            return
        
        # Generate RSA key pair (2048-bit)
        key = RSA.generate(2048)
        private_key = key
        public_key = key.publickey()
        
        # Save private key
        with open(private_key_path, 'wb') as f:
            f.write(private_key.export_key())
        
        # Save public key
        with open(public_key_path, 'wb') as f:
            f.write(public_key.export_key())
    
    except Exception as e:
        raise RuntimeError(f"Failed to generate RSA keys for user '{username}': {str(e)}")


def load_public_key(username):
    """
    Load a user's public RSA key.
    
    Args:
        username (str): The username
    
    Returns:
        RSA.RsaKey: The public key object
    
    Raises:
        FileNotFoundError: If public key file doesn't exist
    """
    try:
        public_key_path = os.path.join(KEYS_DIRECTORY, f"{username}_public.pem")
        
        if not os.path.exists(public_key_path):
            raise FileNotFoundError(f"Public key not found for user '{username}'")
        
        with open(public_key_path, 'rb') as f:
            public_key = RSA.import_key(f.read())
        
        return public_key
    
    except FileNotFoundError:
        raise
    except Exception as e:
        raise FileNotFoundError(f"Error loading public key for '{username}': {str(e)}")


def load_private_key(username):
    """
    Load a user's private RSA key.
    
    Args:
        username (str): The username
    
    Returns:
        RSA.RsaKey: The private key object
    
    Raises:
        FileNotFoundError: If private key file doesn't exist
    """
    try:
        private_key_path = os.path.join(KEYS_DIRECTORY, f"{username}_private.pem")
        
        if not os.path.exists(private_key_path):
            raise FileNotFoundError(f"Private key not found for user '{username}'")
        
        with open(private_key_path, 'rb') as f:
            private_key = RSA.import_key(f.read())
        
        return private_key
    
    except FileNotFoundError:
        raise
    except Exception as e:
        raise FileNotFoundError(f"Error loading private key for '{username}': {str(e)}")


def register_user(username, password):
    """
    Register a new user with credentials.
    
    This function creates a new user account with the provided username and password.
    The password is hashed before storage for security. Duplicate usernames are prevented.
    Automatically generates and stores RSA key pair for the user.
    
    Args:
        username (str): The desired username (must be unique)
        password (str): The user's password
    
    Returns:
        str: Success or error message
    
    Raises:
        TypeError: If input types are incorrect
        ValueError: If username already exists
    """
    # Validate input types
    if not isinstance(username, str):
        raise TypeError(f"Username must be string, not {type(username).__name__}")
    if not isinstance(password, str):
        raise TypeError(f"Password must be string, not {type(password).__name__}")
    
    # Validate username and password are not empty
    if not username.strip():
        raise ValueError("Username cannot be empty")
    if not password.strip():
        raise ValueError("Password cannot be empty")
    
    try:
        # Load existing users
        users = load_users()
        
        # Check if username already exists
        if username in users:
            raise ValueError(f"Username '{username}' already exists")
        
        # Hash the password
        hashed_password = hash_password(password)
        
        # Add new user
        users[username] = hashed_password
        
        # Save updated users to file
        save_users(users)
        
        # Generate RSA keys for the user
        generate_user_rsa_keys(username)
        
        return f"User '{username}' registered successfully"
    
    except (IOError, ValueError, TypeError, RuntimeError) as e:
        raise type(e)(str(e))


def login_user(username, password):
    """
    Authenticate a user with provided credentials.
    
    This function verifies that the provided username and password combination is valid.
    It checks if the username exists and if the password hash matches the stored hash.
    
    Args:
        username (str): The username to authenticate
        password (str): The password to verify
    
    Returns:
        bool: True if authentication is successful, False otherwise
    
    Raises:
        TypeError: If input types are incorrect
    """
    # Validate input types
    if not isinstance(username, str):
        raise TypeError(f"Username must be string, not {type(username).__name__}")
    if not isinstance(password, str):
        raise TypeError(f"Password must be string, not {type(password).__name__}")
    
    try:
        # Load existing users
        users = load_users()
        
        # Check if username exists
        if username not in users:
            return False
        
        # Hash the provided password
        hashed_password = hash_password(password)
        
        # Compare with stored hash
        if users[username] == hashed_password:
            # Backward compatibility: old accounts may predate RSA key persistence.
            generate_user_rsa_keys(username)
            return True
        else:
            return False
    
    except Exception as e:
        # Return False on any error during login
        return False


# ============================================================================
# TEST SECTION
# ============================================================================

if __name__ == "__main__":
    print("=" * 70)
    print("AUTHENTICATION MODULE - TEST SUITE")
    print("=" * 70)
    
    # Clean up any previous test files
    if os.path.exists(USERS_FILE):
        os.remove(USERS_FILE)
        print(f"Cleaned up previous test file: {USERS_FILE}\n")
    
    # Test 1: Register new user
    print("[TEST 1] Register new user")
    print("-" * 70)
    try:
        result = register_user("mahmoud", "secure_password123")
        print(f"✓ TEST 1 PASSED: {result}")
    except Exception as e:
        print(f"✗ TEST 1 FAILED: {str(e)}")
    
    # Test 2: Login with correct password
    print("\n[TEST 2] Login with correct password")
    print("-" * 70)
    try:
        login_result = login_user("mahmoud", "secure_password123")
        if login_result:
            print(f"✓ TEST 2 PASSED: Login successful")
        else:
            print(f"✗ TEST 2 FAILED: Login returned False")
    except Exception as e:
        print(f"✗ TEST 2 FAILED: {str(e)}")
    
    # Test 3: Login with wrong password
    print("\n[TEST 3] Login with wrong password")
    print("-" * 70)
    try:
        login_result = login_user("mahmoud", "wrong_password")
        if not login_result:
            print(f"✓ TEST 3 PASSED: Login correctly rejected with wrong password")
        else:
            print(f"✗ TEST 3 FAILED: Login should have returned False")
    except Exception as e:
        print(f"✗ TEST 3 FAILED: {str(e)}")
    
    # Test 4: Attempt duplicate registration
    print("\n[TEST 4] Attempt duplicate registration")
    print("-" * 70)
    try:
        result = register_user("mahmoud", "another_password")
        print(f"✗ TEST 4 FAILED: Should have raised ValueError for duplicate user")
    except ValueError as e:
        print(f"✓ TEST 4 PASSED: Correctly caught duplicate user error")
        print(f"  Error message: {str(e)}")
    except Exception as e:
        print(f"✗ TEST 4 FAILED with unexpected error: {str(e)}")
    
    # Test 5: Register second user
    print("\n[TEST 5] Register second user")
    print("-" * 70)
    try:
        result = register_user("ali", "password456")
        print(f"✓ TEST 5 PASSED: {result}")
    except Exception as e:
        print(f"✗ TEST 5 FAILED: {str(e)}")
    
    # Test 6: Login non-existent user
    print("\n[TEST 6] Login with non-existent user")
    print("-" * 70)
    try:
        login_result = login_user("nonexistent", "password")
        if not login_result:
            print(f"✓ TEST 6 PASSED: Login correctly rejected for non-existent user")
        else:
            print(f"✗ TEST 6 FAILED: Login should have returned False")
    except Exception as e:
        print(f"✗ TEST 6 FAILED: {str(e)}")
    
    # Test 7: Verify multiple users can be stored
    print("\n[TEST 7] Verify multiple users work independently")
    print("-" * 70)
    try:
        login_mahmoud = login_user("mahmoud", "secure_password123")
        login_ali = login_user("ali", "password456")
        
        if login_mahmoud and login_ali:
            print(f"✓ TEST 7 PASSED: Both users can login independently")
        else:
            print(f"✗ TEST 7 FAILED: Not all users can login")
    except Exception as e:
        print(f"✗ TEST 7 FAILED: {str(e)}")
    
    # Test 8: Type checking
    print("\n[TEST 8] Type validation - non-string username")
    print("-" * 70)
    try:
        register_user(123, "password")
        print(f"✗ TEST 8 FAILED: Should have raised TypeError")
    except TypeError as e:
        print(f"✓ TEST 8 PASSED: Correctly caught TypeError")
        print(f"  Error message: {str(e)}")
    except Exception as e:
        print(f"✗ TEST 8 FAILED with unexpected error: {str(e)}")
    
    # Test 9: Password hashing verification
    print("\n[TEST 9] Verify passwords are hashed (not plaintext)")
    print("-" * 70)
    try:
        users = load_users()
        stored_hash = users.get("mahmoud")
        plaintext_password = "secure_password123"
        
        if stored_hash != plaintext_password:
            print(f"✓ TEST 9 PASSED: Passwords are hashed, not stored as plaintext")
            print(f"  Stored hash: {stored_hash[:16]}... (truncated)")
        else:
            print(f"✗ TEST 9 FAILED: Password appears to be stored as plaintext")
    except Exception as e:
        print(f"✗ TEST 9 FAILED: {str(e)}")
    
    # Display user data summary
    print("\n[USER DATA SUMMARY]")
    print("-" * 70)
    try:
        users = load_users()
        print(f"Total users registered: {len(users)}")
        for username, password_hash in users.items():
            print(f"  - {username}: {password_hash[:16]}... (SHA-256 hash)")
    except Exception as e:
        print(f"Error reading user data: {str(e)}")
    
    # Cleanup
    print("\n[CLEANUP]")
    print("-" * 70)
    try:
        if os.path.exists(USERS_FILE):
            os.remove(USERS_FILE)
            print(f"✓ Cleaned up test file: {USERS_FILE}")
    except Exception as e:
        print(f"Note: Could not clean up test file: {str(e)}")
    
    print("\n" + "=" * 70)
    print("TEST SUITE COMPLETED")
    print("=" * 70)
