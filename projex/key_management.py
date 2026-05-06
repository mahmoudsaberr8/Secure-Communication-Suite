"""
Key Management Module: Cryptographic Key Handling

This module provides key management functionality for generating, storing, and
retrieving cryptographic keys. Proper key management is essential for maintaining
the security of any cryptographic system.

Functions:
    - generate_AES_key(): Generates a random AES encryption key
    - save_key(filename, key): Saves a key to a file
    - load_key(filename): Loads a key from a file
"""

from Crypto.Random import get_random_bytes


def generate_AES_key():
    """
    Generate a random AES encryption key.
    
    This function generates a secure random key suitable for use with AES encryption.
    AES-128 uses a 16-byte (128-bit) key for strong encryption.
    
    Args:
        None
    
    Returns:
        bytes: A random AES-128 key (16 bytes)
    
    Raises:
        RuntimeError: If key generation fails
    """
    try:
        # Generate a random 16-byte key for AES-128 encryption
        key = get_random_bytes(16)
        return key
    except Exception as e:
        raise RuntimeError(f"Failed to generate AES key: {str(e)}")


def save_key(filename, key):
    """
    Save a cryptographic key to a file.
    
    This function saves a cryptographic key to the specified file in binary mode.
    The key is stored as raw bytes without any conversion or encryption.
    
    Args:
        filename (str): The path where the key will be saved
        key (bytes): The key to be saved
    
    Returns:
        None
    
    Raises:
        IOError: If file cannot be written
        TypeError: If key type is invalid
    """
    # Validate that key is bytes
    if not isinstance(key, bytes):
        raise TypeError(f"Key must be bytes, not {type(key).__name__}")
    
    # Validate filename
    if not isinstance(filename, str):
        raise TypeError(f"Filename must be string, not {type(filename).__name__}")
    
    try:
        # Write key to file in binary mode
        with open(filename, 'wb') as f:
            f.write(key)
    except IOError as e:
        raise IOError(f"Failed to save key to '{filename}': {str(e)}")
    except Exception as e:
        raise IOError(f"Unexpected error while saving key: {str(e)}")


def load_key(filename):
    """
    Load a cryptographic key from a file.
    
    This function retrieves a cryptographic key from the specified file in binary mode.
    The key is read as raw bytes.
    
    Args:
        filename (str): The path to the file containing the key
    
    Returns:
        bytes: The loaded cryptographic key
    
    Raises:
        IOError: If file cannot be read
        FileNotFoundError: If the specified file does not exist
    """
    # Validate filename
    if not isinstance(filename, str):
        raise TypeError(f"Filename must be string, not {type(filename).__name__}")
    
    try:
        # Read key from file in binary mode
        with open(filename, 'rb') as f:
            key = f.read()
        return key
    except FileNotFoundError as e:
        raise FileNotFoundError(f"Key file '{filename}' not found: {str(e)}")
    except IOError as e:
        raise IOError(f"Failed to load key from '{filename}': {str(e)}")
    except Exception as e:
        raise IOError(f"Unexpected error while loading key: {str(e)}")


# ============================================================================
# TEST SECTION
# ============================================================================

if __name__ == "__main__":
    print("=" * 70)
    print("KEY MANAGEMENT MODULE - TEST SUITE")
    print("=" * 70)
    
    # Test 1: Generate, Save, and Load Key
    print("\n[TEST 1] Generate AES key, save to file, and load from file")
    print("-" * 70)
    
    try:
        # Step 1: Generate AES key
        print("Step 1: Generating AES key...")
        original_key = generate_AES_key()
        print(f"✓ Key generated successfully")
        print(f"  - Key length: {len(original_key)} bytes")
        print(f"  - Key (hex): {original_key.hex()}")
        
        # Step 2: Save key to file
        test_filename = "aes_key.bin"
        print(f"\nStep 2: Saving key to '{test_filename}'...")
        save_key(test_filename, original_key)
        print(f"✓ Key saved successfully")
        
        # Step 3: Load key from file
        print(f"\nStep 3: Loading key from '{test_filename}'...")
        loaded_key = load_key(test_filename)
        print(f"✓ Key loaded successfully")
        print(f"  - Key length: {len(loaded_key)} bytes")
        print(f"  - Key (hex): {loaded_key.hex()}")
        
        # Step 4: Verify keys match
        print(f"\nStep 4: Verifying keys match...")
        if original_key == loaded_key:
            print(f"✓ TEST 1 PASSED: Original key == Loaded key")
        else:
            print(f"✗ TEST 1 FAILED: Keys do not match!")
            
    except Exception as e:
        print(f"✗ TEST 1 FAILED with error: {str(e)}")
    
    # Test 2: Generate multiple keys and verify they are different
    print("\n\n[TEST 2] Generate multiple keys and verify uniqueness")
    print("-" * 70)
    
    try:
        print("Generating 3 different AES keys...")
        key1 = generate_AES_key()
        key2 = generate_AES_key()
        key3 = generate_AES_key()
        
        print(f"Key 1 (hex): {key1.hex()}")
        print(f"Key 2 (hex): {key2.hex()}")
        print(f"Key 3 (hex): {key3.hex()}")
        
        # Verify all keys are unique
        if key1 != key2 and key2 != key3 and key1 != key3:
            print(f"✓ TEST 2 PASSED: All keys are unique")
        else:
            print(f"✗ TEST 2 FAILED: Keys are not sufficiently random!")
            
    except Exception as e:
        print(f"✗ TEST 2 FAILED with error: {str(e)}")
    
    # Test 3: Error handling - Invalid input types
    print("\n\n[TEST 3] Error handling - Invalid input types")
    print("-" * 70)
    
    try:
        print("Attempting to save non-bytes key...")
        invalid_key = "this is not bytes"
        save_key("test.bin", invalid_key)
        print(f"✗ TEST 3 FAILED: Should have raised TypeError")
    except TypeError as e:
        print(f"✓ TEST 3 PASSED: Correctly caught TypeError")
        print(f"  Error message: {str(e)}")
    except Exception as e:
        print(f"✗ TEST 3 FAILED with unexpected error: {str(e)}")
    
    # Test 4: Error handling - File not found
    print("\n\n[TEST 4] Error handling - File not found")
    print("-" * 70)
    
    try:
        print("Attempting to load from non-existent file...")
        load_key("nonexistent_key_file.bin")
        print(f"✗ TEST 4 FAILED: Should have raised FileNotFoundError")
    except FileNotFoundError as e:
        print(f"✓ TEST 4 PASSED: Correctly caught FileNotFoundError")
        print(f"  Error message: {str(e)}")
    except Exception as e:
        print(f"✗ TEST 4 FAILED with unexpected error: {str(e)}")
    
    # Cleanup
    print("\n\n[CLEANUP]")
    print("-" * 70)
    try:
        import os
        if os.path.exists("aes_key.bin"):
            os.remove("aes_key.bin")
            print("✓ Cleaned up test file: aes_key.bin")
    except Exception as e:
        print(f"Note: Could not clean up test file: {str(e)}")
    
    print("\n" + "=" * 70)
    print("TEST SUITE COMPLETED")
    print("=" * 70)
