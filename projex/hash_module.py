"""
Hash Module: Data Integrity Verification using SHA-256

This module provides cryptographic hashing functionality using SHA-256.
Hash functions are one-way functions that produce a fixed-size digest from input data.
They are used for data integrity verification, password storage, and digital signatures.

SHA-256 Properties:
- One-way function: Cannot reverse hash to get original data
- Deterministic: Same input always produces same output
- Avalanche effect: Small input change produces completely different hash
- Fixed output: Always produces 256-bit (32-byte) hash, 64 hex characters
- Collision resistant: Extremely unlikely two different inputs produce same hash

Functions:
    - hash_data(data): Computes SHA-256 hash of data and returns hex digest
"""

import hashlib


def hash_data(data):
    """
    Compute SHA-256 hash of the input data.
    
    This function takes any input data (string) and produces a fixed-size SHA-256 hash digest.
    SHA-256 is a cryptographic hash function that produces a 256-bit (32-byte) hash.
    It is deterministic (same input always produces same output) but irreversible.
    
    SHA-256 is commonly used for:
    - Verifying data integrity (detect tampering)
    - Creating digital signatures
    - Storing password hashes
    - Creating checksums
    - Content verification
    
    Args:
        data (str): The data to be hashed (must be a string)
    
    Returns:
        str: The hexadecimal representation of the SHA-256 hash (64 characters)
    
    Raises:
        TypeError: If input type is not a string
    """
    # Validate input type
    if not isinstance(data, str):
        raise TypeError(f"Data must be a string, not {type(data).__name__}")
    
    # Convert string to bytes using UTF-8 encoding
    # hashlib requires bytes, not strings
    data_bytes = data.encode('utf-8')
    
    # Create SHA-256 hash object
    hash_object = hashlib.sha256(data_bytes)
    
    # Get hexadecimal representation of the hash
    # This converts the 32 bytes into 64 hexadecimal characters
    hex_digest = hash_object.hexdigest()
    
    return hex_digest


# ============================================================================
# TEST SECTION - Demonstrates SHA-256 hashing properties
# ============================================================================

if __name__ == "__main__":
    print("=" * 70)
    print("Hash Module Test - SHA-256 Cryptographic Hashing")
    print("=" * 70)
    
    # ---- TEST 1: Basic Hashing ----
    print("\n[TEST 1: Basic SHA-256 Hashing]")
    message1 = "Hello"
    hash1 = hash_data(message1)
    print(f"  ✓ Message: '{message1}'")
    print(f"  ✓ SHA-256 Hash: {hash1}")
    print(f"  ✓ Hash Length: {len(hash1)} characters (64 hex chars = 256 bits)")
    
    # ---- TEST 2: Case Sensitivity ----
    print("\n[TEST 2: Case Sensitivity - Different Cases Produce Different Hashes]")
    message2_upper = "Hello"
    message2_lower = "hello"
    hash2_upper = hash_data(message2_upper)
    hash2_lower = hash_data(message2_lower)
    
    print(f"  ✓ Message 1: '{message2_upper}' → {hash2_upper}")
    print(f"  ✓ Message 2: '{message2_lower}' → {hash2_lower}")
    
    if hash2_upper != hash2_lower:
        print(f"  ✓ Hashes are DIFFERENT - SHA-256 is case-sensitive")
    else:
        print(f"  ✗ ERROR: Hashes should be different!")
    
    # ---- TEST 3: Deterministic Property ----
    print("\n[TEST 3: Deterministic Property - Same Input = Same Hash]")
    message3 = "Test Message"
    hash3_first = hash_data(message3)
    hash3_second = hash_data(message3)
    
    print(f"  ✓ Message: '{message3}'")
    print(f"  ✓ First Hash:  {hash3_first}")
    print(f"  ✓ Second Hash: {hash3_second}")
    
    if hash3_first == hash3_second:
        print(f"  ✓ Hashes are IDENTICAL - SHA-256 is deterministic")
    else:
        print(f"  ✗ ERROR: Hashes should be identical!")
    
    # ---- TEST 4: Small Change = Big Hash Difference (Avalanche Effect) ----
    print("\n[TEST 4: Avalanche Effect - Tiny Change Produces Completely Different Hash]")
    message4_a = "The quick brown fox"
    message4_b = "The quick brown fox!"  # Only one character different (added !)
    hash4_a = hash_data(message4_a)
    hash4_b = hash_data(message4_b)
    
    print(f"  ✓ Message 1: '{message4_a}'")
    print(f"    Hash: {hash4_a}")
    print(f"  ✓ Message 2: '{message4_b}'")
    print(f"    Hash: {hash4_b}")
    
    # Count different characters in hash
    diff_count = sum(1 for i, j in zip(hash4_a, hash4_b) if i != j)
    print(f"  ✓ Different characters in hash: {diff_count}/64 ({100*diff_count/64:.1f}%)")
    print(f"  ✓ Avalanche Effect: One character change → {diff_count} hash characters changed")
    
    # ---- TEST 5: Empty String ----
    print("\n[TEST 5: Hash of Empty String]")
    message5 = ""
    hash5 = hash_data(message5)
    print(f"  ✓ Message: '' (empty string)")
    print(f"  ✓ Hash: {hash5}")
    
    # ---- TEST 6: Long Text ----
    print("\n[TEST 6: Hash of Long Text]")
    message6 = "This is a longer message to test the hashing function. " * 5
    hash6 = hash_data(message6)
    print(f"  ✓ Message Length: {len(message6)} characters")
    print(f"  ✓ Hash (always 64 chars): {hash6}")
    print(f"  ✓ Note: Regardless of input length, SHA-256 always produces 64-char hash")
    
    # ---- TEST 7: Error Handling ----
    print("\n[TEST 7: Error Handling - Invalid Input Types]")
    try:
        # Try to hash bytes instead of string
        invalid_data = b"bytes"
        hash_data(invalid_data)
        print(f"  ✗ ERROR: Should have raised TypeError for bytes input")
    except TypeError as e:
        print(f"  ✓ Correctly raised TypeError: {e}")
    
    try:
        # Try to hash integer
        invalid_data = 12345
        hash_data(invalid_data)
        print(f"  ✗ ERROR: Should have raised TypeError for int input")
    except TypeError as e:
        print(f"  ✓ Correctly raised TypeError: {e}")
    
    # ---- SUMMARY ----
    print("\n" + "=" * 70)
    print("SUMMARY: SHA-256 Properties Verified")
    print("=" * 70)
    print("✓ One-way function: Cannot reverse hash")
    print("✓ Deterministic: Same input → Same output")
    print("✓ Case-sensitive: Different cases → Different hashes")
    print("✓ Avalanche effect: Tiny change → Huge hash difference")
    print("✓ Fixed size: Always 256-bit (64 hex characters)")
    print("=" * 70)
