"""
RSA Module: Asymmetric Encryption using RSA-2048

This module provides RSA (Rivest-Shamir-Adleman) functionality for asymmetric encryption.
RSA uses a pair of keys: a public key for encryption and a private key for decryption.
This implementation uses PKCS1_OAEP padding for secure encryption of small data like AES keys.

Functions:
    - generate_keys(): Generates an RSA 2048-bit public-private key pair
    - encrypt_RSA(data, public_key): Encrypts data using RSA public key with OAEP padding
    - decrypt_RSA(ciphertext, private_key): Decrypts data using RSA private key with OAEP padding
"""

from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
from Crypto.Random import get_random_bytes


def generate_keys():
    """
    Generate an RSA 2048-bit public-private key pair.
    
    This function generates a pair of RSA keys suitable for asymmetric encryption.
    The public key is used for encryption and can be freely distributed, while
    the private key must be kept secure and is used for decryption.
    
    RSA-2048 provides strong security for asymmetric operations.
    
    Args:
        None
    
    Returns:
        tuple: A tuple containing (private_key, public_key)
            - private_key (RSA.RsaKey): The private key (keep secure!)
            - public_key (RSA.RsaKey): The public key (can be shared)
    
    Raises:
        RuntimeError: If key generation fails
    """
    try:
        # Generate 2048-bit RSA key pair
        key = RSA.generate(2048)
        
        # Extract private and public keys
        private_key = key
        public_key = key.publickey()
        
        return private_key, public_key
    
    except Exception as e:
        raise RuntimeError(f"Failed to generate RSA keys: {str(e)}")


def encrypt_RSA(data, public_key):
    """
    Encrypt data using RSA public key encryption with PKCS1_OAEP padding.
    
    This function encrypts small data (typically up to 190 bytes for RSA-2048)
    using a public RSA key. PKCS1_OAEP padding provides optimal asymmetric
    encryption padding for secure encryption.
    
    Args:
        data (bytes): The data to be encrypted (must be bytes)
        public_key (RSA.RsaKey): The RSA public key object
    
    Returns:
        bytes: The encrypted ciphertext
    
    Raises:
        ValueError: If data is too large to encrypt or public key is invalid
        TypeError: If input types are incorrect
    """
    # Validate inputs
    if not isinstance(data, bytes):
        raise TypeError("Data must be bytes")
    
    if not hasattr(public_key, 'encrypt'):
        raise TypeError("Invalid public key object")
    
    try:
        # Create PKCS1_OAEP cipher with public key
        cipher = PKCS1_OAEP.new(public_key)
        
        # Encrypt the data
        ciphertext = cipher.encrypt(data)
        
        return ciphertext
    
    except ValueError as e:
        raise ValueError(f"Encryption failed - data may be too large: {str(e)}")
    except Exception as e:
        raise ValueError(f"Encryption failed: {str(e)}")


def decrypt_RSA(ciphertext, private_key):
    """
    Decrypt data using RSA private key decryption with PKCS1_OAEP padding.
    
    This function decrypts data that was encrypted with the corresponding
    RSA public key. Only the holder of the private key can decrypt this data.
    
    Args:
        ciphertext (bytes): The encrypted ciphertext to be decrypted
        private_key (RSA.RsaKey): The RSA private key object
    
    Returns:
        bytes: The decrypted plaintext
    
    Raises:
        ValueError: If private key is invalid or decryption fails
        TypeError: If input types are incorrect
    """
    # Validate inputs
    if not isinstance(ciphertext, bytes):
        raise TypeError("Ciphertext must be bytes")
    
    if not hasattr(private_key, 'decrypt'):
        raise TypeError("Invalid private key object")
    
    try:
        # Create PKCS1_OAEP cipher with private key
        cipher = PKCS1_OAEP.new(private_key)
        
        # Decrypt the ciphertext
        plaintext = cipher.decrypt(ciphertext)
        
        return plaintext
    
    except ValueError as e:
        raise ValueError(f"Decryption failed - corrupted data or wrong key: {str(e)}")
    except Exception as e:
        raise ValueError(f"Decryption failed: {str(e)}")


# ============================================================================
# TEST SECTION - Demonstrates RSA key generation and AES key encryption
# ============================================================================

if __name__ == "__main__":
    print("=" * 70)
    print("RSA Module Test - RSA-2048 Asymmetric Encryption")
    print("=" * 70)
    
    # ---- KEY GENERATION ----
    print("\n[KEY GENERATION]")
    private_key, public_key = generate_keys()
    print(f"  ✓ RSA-2048 key pair generated successfully")
    print(f"  ✓ Private Key: {private_key.n > 0}")
    print(f"  ✓ Public Key: {public_key.n > 0}")
    print(f"  ✓ Key size: {private_key.size_in_bits()} bits")
    
    # ---- TEST 1: Encrypt/Decrypt AES Key (16 bytes) ----
    print("\n[TEST 1: AES Key Encryption/Decryption]")
    
    # Generate random 16-byte AES key
    original_aes_key = get_random_bytes(16)
    print(f"  ✓ Original AES Key (16 bytes): {original_aes_key.hex()}")
    
    # Encrypt AES key with public key
    print("\n  [ENCRYPTION]")
    encrypted_aes_key = encrypt_RSA(original_aes_key, public_key)
    print(f"    ✓ Encrypted AES Key: {encrypted_aes_key.hex()[:50]}... ({len(encrypted_aes_key)} bytes)")
    
    # Decrypt with private key
    print("\n  [DECRYPTION]")
    decrypted_aes_key = decrypt_RSA(encrypted_aes_key, private_key)
    print(f"    ✓ Decrypted AES Key: {decrypted_aes_key.hex()}")
    
    # Verify
    print("\n  [VERIFICATION]")
    if original_aes_key == decrypted_aes_key:
        print("    ✓ SUCCESS: AES key matches!")
        print(f"      Original:  {original_aes_key.hex()}")
        print(f"      Decrypted: {decrypted_aes_key.hex()}")
    else:
        print("    ✗ FAILURE: AES key does not match!")
    
    # ---- TEST 2: Encrypt/Decrypt Message ----
    print("\n" + "=" * 70)
    print("[TEST 2: Message Encryption/Decryption]")
    
    original_message = b"Secret Message"
    print(f"  ✓ Original Message: {original_message}")
    
    # Encrypt message
    encrypted_message = encrypt_RSA(original_message, public_key)
    print(f"  ✓ Encrypted Message: {encrypted_message.hex()[:50]}... ({len(encrypted_message)} bytes)")
    
    # Decrypt message
    decrypted_message = decrypt_RSA(encrypted_message, private_key)
    print(f"  ✓ Decrypted Message: {decrypted_message}")
    
    if original_message == decrypted_message:
        print("  ✓ Test 2 PASSED")
    else:
        print("  ✗ Test 2 FAILED")
    
    print("\n" + "=" * 70)
