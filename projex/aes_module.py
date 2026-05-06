"""
AES Module: Symmetric Encryption using AES-128 in EAX Mode

This module provides AES (Advanced Encryption Standard) functionality for encrypting
and decrypting data using symmetric encryption. Uses EAX mode for authenticated encryption
which provides both confidentiality and authenticity.

Functions:
    - encrypt_AES(plaintext, key): Encrypts plaintext and returns ciphertext with nonce and tag
    - decrypt_AES(ciphertext, key, nonce, tag): Decrypts and verifies ciphertext
"""

from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes


def encrypt_AES(plaintext, key):
    """
    Encrypt plaintext using AES-128 in EAX mode (authenticated encryption).
    
    EAX mode provides both encryption (confidentiality) and authentication.
    A random nonce is generated automatically for each encryption.
    
    Args:
        plaintext (str): The data to be encrypted
        key (bytes): The AES encryption key (must be 16 bytes for AES-128)
    
    Returns:
        tuple: (ciphertext, nonce, tag)
            - ciphertext (bytes): The encrypted data
            - nonce (bytes): The randomly generated nonce (required for decryption)
            - tag (bytes): The authentication tag for integrity verification
    
    Raises:
        ValueError: If key length is not 16 bytes
        TypeError: If plaintext is not a string or key is not bytes
    """
    # Validate inputs
    if not isinstance(key, bytes):
        raise TypeError("Key must be bytes")
    if len(key) != 16:
        raise ValueError("Key must be 16 bytes for AES-128")
    if not isinstance(plaintext, str):
        raise TypeError("Plaintext must be a string")
    
    # Convert plaintext string to bytes using UTF-8 encoding
    plaintext_bytes = plaintext.encode('utf-8')
    
    # Create AES cipher in EAX mode
    # EAX mode automatically generates a random nonce
    cipher = AES.new(key, AES.MODE_EAX)
    
    # Encrypt the plaintext and generate authentication tag
    ciphertext, tag = cipher.encrypt_and_digest(plaintext_bytes)
    
    # Return ciphertext, nonce, and tag (all needed for decryption)
    return ciphertext, cipher.nonce, tag


def decrypt_AES(ciphertext, key, nonce, tag):
    """
    Decrypt ciphertext using AES-128 in EAX mode with authentication verification.
    
    This function decrypts data that was encrypted with encrypt_AES(). It verifies
    the authentication tag to ensure the message has not been tampered with.
    
    Args:
        ciphertext (bytes): The encrypted data to be decrypted
        key (bytes): The AES decryption key (must be 16 bytes for AES-128)
        nonce (bytes): The nonce used during encryption
        tag (bytes): The authentication tag generated during encryption
    
    Returns:
        str: The decrypted plaintext
    
    Raises:
        ValueError: If key length is invalid or tag verification fails
        TypeError: If input types are incorrect
    """
    # Validate inputs
    if not isinstance(key, bytes):
        raise TypeError("Key must be bytes")
    if len(key) != 16:
        raise ValueError("Key must be 16 bytes for AES-128")
    if not isinstance(ciphertext, bytes):
        raise TypeError("Ciphertext must be bytes")
    if not isinstance(nonce, bytes):
        raise TypeError("Nonce must be bytes")
    if not isinstance(tag, bytes):
        raise TypeError("Tag must be bytes")
    
    try:
        # Recreate the cipher using the same nonce
        cipher = AES.new(key, AES.MODE_EAX, nonce=nonce)
        
        # Decrypt the ciphertext
        plaintext_bytes = cipher.decrypt(ciphertext)
        
        # Verify the authentication tag
        # This ensures the message hasn't been tampered with
        cipher.verify(tag)
        
        # Convert decrypted bytes back to string using UTF-8 decoding
        plaintext = plaintext_bytes.decode('utf-8')
        
        return plaintext
    
    except ValueError as e:
        # Tag verification failed - message may have been tampered with
        raise ValueError(f"Authentication verification failed - message may be corrupted: {str(e)}")


# ============================================================================
# TEST SECTION - Demonstrates encryption and decryption
# ============================================================================

if __name__ == "__main__":
    print("=" * 70)
    print("AES Module Test - AES-128 EAX Mode Authenticated Encryption")
    print("=" * 70)
    
    # Generate a random 16-byte AES key
    key = get_random_bytes(16)
    print(f"\n✓ Generated AES-128 Key (16 bytes): {key.hex()}")
    
    # Original message to encrypt
    original_message = "Hello"
    print(f"\n✓ Original Message: '{original_message}'")
    
    # ---- ENCRYPTION ----
    print("\n[ENCRYPTION PROCESS]")
    ciphertext, nonce, tag = encrypt_AES(original_message, key)
    print(f"  ✓ Ciphertext: {ciphertext.hex()}")
    print(f"  ✓ Nonce (16 bytes): {nonce.hex()}")
    print(f"  ✓ Auth Tag (16 bytes): {tag.hex()}")
    
    # ---- DECRYPTION ----
    print("\n[DECRYPTION PROCESS]")
    decrypted_message = decrypt_AES(ciphertext, key, nonce, tag)
    print(f"  ✓ Decrypted Message: '{decrypted_message}'")
    
    # ---- VERIFICATION ----
    print("\n" + "=" * 70)
    if original_message == decrypted_message:
        print("✓ SUCCESS: Original and decrypted messages match!")
        print(f"  Original:  '{original_message}'")
        print(f"  Decrypted: '{decrypted_message}'")
    else:
        print("✗ FAILURE: Messages do not match!")
    print("=" * 70)
    
    # ---- TEST WITH LONGER TEXT ----
    print("\n[TEST 2: Longer Message]")
    long_message = "This is a longer message to test AES encryption!"
    print(f"Original: '{long_message}'")
    
    ciphertext2, nonce2, tag2 = encrypt_AES(long_message, key)
    decrypted_message2 = decrypt_AES(ciphertext2, key, nonce2, tag2)
    
    if long_message == decrypted_message2:
        print(f"Decrypted: '{decrypted_message2}'")
        print("✓ Test 2 PASSED")
    else:
        print("✗ Test 2 FAILED")
    
    print("\n" + "=" * 70)
