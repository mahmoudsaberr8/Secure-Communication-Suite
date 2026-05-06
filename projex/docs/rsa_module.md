# RSA Module Documentation

---

## 1) Module Title

`rsa_module.py` - Asymmetric Encryption with RSA-2048 and OAEP

## 2) Purpose of the Module

This module encrypts small sensitive data using a public key, and decrypts it using a private key. In this project, its main job is to encrypt the AES session key.

## 3) Why This Module is Important

- Enables secure key exchange between users who never met.
- Receiver can publish public key safely.
- Only receiver's private key can recover encrypted AES key.

## 4) Real-World Analogy

Mailbox analogy:
- Public key = open mailbox slot everyone can drop letters into.
- Private key = secret key that opens mailbox.
- Anyone can send secure data; only owner can read it.

## 5) Cryptographic Concept

| Concept | Meaning |
|---|---|
| Public-key crypto | Uses key pair: public + private |
| RSA-2048 | 2048-bit RSA key size |
| OAEP padding | Secure randomized padding for RSA encryption |

## 6) Step-by-Step Workflow

1. Generate RSA key pair (`generate_keys`).
2. Share public key with senders.
3. Sender encrypts AES key using `encrypt_RSA`.
4. Receiver decrypts AES key using `decrypt_RSA`.
5. Receiver uses decrypted AES key to decrypt the message.

## 7) Functions Explained One-by-One

| Function | What it does | Returns |
|---|---|---|
| `generate_keys()` | Creates RSA-2048 private/public keys | `(private_key, public_key)` |
| `encrypt_RSA(data, public_key)` | Encrypts bytes with public key + OAEP | ciphertext bytes |
| `decrypt_RSA(ciphertext, private_key)` | Decrypts bytes with private key + OAEP | plaintext bytes |

## 8) Input/Output Examples

| Item | Example |
|---|---|
| AES key input | 16 random bytes |
| RSA encrypted output | 256-byte ciphertext (for RSA-2048) |
| Decrypted output | original 16-byte AES key |

## 9) Example Code Snippet

```python
from rsa_module import generate_keys, encrypt_RSA, decrypt_RSA
from Crypto.Random import get_random_bytes

private_key, public_key = generate_keys()
aes_key = get_random_bytes(16)

encrypted_key = encrypt_RSA(aes_key, public_key)
decrypted_key = decrypt_RSA(encrypted_key, private_key)
print(aes_key == decrypted_key)  # True
```

## 10) How This Module Connects to Other Modules

- `auth.py` generates/stores per-user RSA keys in `keys/`.
- `integration.py` encrypts AES key with receiver public key.
- `integration.py` decrypts AES key with receiver private key.

## 11) Security Concepts Used

- **Asymmetric trust model**
- **Key confidentiality** (private key never shared)
- **Padding security** via OAEP

## 12) Common Beginner Mistakes

- Trying to encrypt long messages directly with RSA.
- Losing private key file and expecting decryption to work.
- Treating public key as secret.
- Skipping OAEP and using insecure raw RSA patterns.

## 13) Summary Section

`rsa_module.py` solves secure key transport. It is intentionally used for **AES key encryption only**, not full message encryption.

---

## Why RSA Encrypts AES Key Only

- RSA is computationally expensive.
- RSA input size is limited.
- AES is designed for fast bulk encryption.

So hybrid design is:
1. AES encrypts message text.
2. RSA encrypts the AES key.

### Key Exchange Diagram

```text
Sender                                 Receiver
  |                                       |
  |--- get receiver public key ---------->|
  |                                       |
  | AES key (random 16 bytes)             |
  | RSA encrypt AES key with public key   |
  |---------------- encrypted AES key ---->|
  |---------------- encrypted message ---->|
                                          |
                              RSA decrypt AES key (private key)
                              AES decrypt message
```
