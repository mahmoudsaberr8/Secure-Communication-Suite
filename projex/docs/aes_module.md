# AES Module Documentation

---

## 1) Module Title

`aes_module.py` - Symmetric Encryption with AES-128 in EAX mode

## 2) Purpose of the Module

This module protects message content by converting readable text (plaintext) into unreadable data (ciphertext), then converting it back when the correct key is available.

## 3) Why This Module is Important

- Without encryption, anyone reading stored messages can see private data.
- AES is fast, strong, and ideal for encrypting message bodies.
- EAX mode gives **confidentiality + integrity check** in one workflow.

## 4) Real-World Analogy

Think of AES as a **high-speed digital lockbox**:
- The message is the paper inside.
- The AES key is the lock key.
- The nonce is a one-time serial number on that lockbox.
- The tag is a tamper sticker: if changed, verification fails.

## 5) Cryptographic Concept

| Concept | Meaning |
|---|---|
| Symmetric encryption | Same key is used for encryption and decryption |
| AES-128 | AES with a 128-bit key (16 bytes) |
| EAX mode | Authenticated encryption mode (encrypt + integrity tag) |
| Nonce | Unique random value used once per encryption |
| Authentication tag | Proof ciphertext was not modified |

## 6) Step-by-Step Workflow

### Encryption (`encrypt_AES`)
1. Validate key type and length (must be 16 bytes).
2. Convert plaintext string to UTF-8 bytes.
3. Create AES cipher in EAX mode.
4. Encrypt bytes and generate authentication tag.
5. Return `(ciphertext, nonce, tag)`.

### Decryption (`decrypt_AES`)
1. Validate all inputs (`ciphertext`, `key`, `nonce`, `tag`).
2. Rebuild AES cipher with same key and nonce.
3. Decrypt ciphertext into plaintext bytes.
4. Verify authentication tag.
5. Decode bytes into UTF-8 string and return plaintext.

## 7) Functions Explained One-by-One

| Function | What it does | Returns |
|---|---|---|
| `encrypt_AES(plaintext, key)` | Encrypts a text message using AES-EAX | `ciphertext, nonce, tag` |
| `decrypt_AES(ciphertext, key, nonce, tag)` | Decrypts and verifies integrity | plaintext string |

## 8) Input/Output Examples

| Item | Example |
|---|---|
| Plaintext | `Hello Bob, meeting at 5.` |
| AES key (hex) | `8f2d...` (16 bytes total) |
| Ciphertext (hex) | `47a9c5...` |
| Nonce (hex) | `a11f2e...` |
| Tag (hex) | `9d02ab...` |

## 9) Example Code Snippet

```python
from key_management import generate_AES_key
from aes_module import encrypt_AES, decrypt_AES

key = generate_AES_key()  # 16 bytes
plaintext = "Hello Bob, meeting at 5."

ciphertext, nonce, tag = encrypt_AES(plaintext, key)
decrypted = decrypt_AES(ciphertext, key, nonce, tag)
print(decrypted)  # Hello Bob, meeting at 5.
```

## 10) How This Module Connects to Other Modules

- `integration.py` calls `encrypt_AES()` before storing messages.
- `integration.py` calls `decrypt_AES()` when receiver opens inbox.
- `key_management.py` provides fresh AES keys.
- `rsa_module.py` secures the AES key for delivery to receiver.

## 11) Security Concepts Used

- **Confidentiality:** encrypted message cannot be read without key.
- **Integrity:** tag verification detects tampering.
- **Randomness:** nonce and key generation reduce pattern leaks.

## 12) Common Beginner Mistakes

- Reusing same key and nonce pair repeatedly.
- Passing string key instead of bytes key.
- Ignoring tag verification errors during decryption.
- Trying to decrypt with wrong key length.

## 13) Summary Section

`aes_module.py` is the core message-protection module. It uses AES-128 in EAX mode to provide fast encryption plus authenticity checks. This is why the system encrypts full messages with AES, then uses RSA only for protecting the small AES key.

---

## Why AES is used for messages instead of RSA

AES is chosen for message bodies because:
- **Speed:** AES is much faster than RSA for bulk data.
- **Efficiency:** RSA has strict size limits per operation.
- **Design best practice:** modern systems use hybrid crypto: AES for data, RSA for key exchange.

### Mini Diagram (AES workflow)

```text
Plaintext
   |
   | + AES Key (16 bytes) + Random Nonce
   v
AES-128 EAX Encrypt
   |
   +--> Ciphertext
   +--> Nonce
   +--> Tag (integrity proof)

To decrypt:
Ciphertext + Key + Nonce + Tag --> AES-128 EAX Decrypt/Verify --> Plaintext
```
