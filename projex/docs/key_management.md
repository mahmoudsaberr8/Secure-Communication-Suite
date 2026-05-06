# Key Management Documentation

---

## 1) Module Title

`key_management.py` - AES key generation and key file operations

## 2) Purpose of the Module

Provides secure generation, saving, and loading of cryptographic keys used by other modules.

## 3) Why This Module is Important

- Crypto is only as secure as its key handling.
- Weak or lost keys break confidentiality.
- Repeatable secure storage is required for persistent messaging.

## 4) Real-World Analogy

If encrypted messages are safes, this module is the **key office** that issues and stores keys correctly.

## 5) Cryptographic Concept

| Concept | Meaning |
|---|---|
| Key entropy | Randomness quality of generated keys |
| AES-128 key | 16-byte symmetric key |
| Persistence | Keeping key material available between app runs |

## 6) Step-by-Step Workflow

1. Generate random AES key using secure random generator.
2. Save key bytes using binary mode.
3. Load key bytes later for decryption.
4. Pass keys to AES/RSA modules.

## 7) Functions Explained One-by-One

| Function | What it does | Returns |
|---|---|---|
| `generate_AES_key()` | Generates random 16-byte AES key | bytes |
| `save_key(filename, key)` | Writes key bytes to file | None |
| `load_key(filename)` | Reads key bytes from file | bytes |

## 8) Input/Output Examples

| Operation | Example |
|---|---|
| Generated key | `b'\x8f...\x1a'` |
| Hex display | `8f4ac1...` |
| Save path | `keys/session_key.bin` |

## 9) Example Code Snippet

```python
from key_management import generate_AES_key, save_key, load_key

key = generate_AES_key()
save_key("keys/temp_aes.bin", key)
loaded = load_key("keys/temp_aes.bin")
print(key == loaded)  # True
```

## 10) How This Module Connects to Other Modules

- `integration.py` calls `generate_AES_key()` for each outgoing message.
- `aes_module.py` uses generated AES key for encryption.
- `auth.py` manages persistent RSA key files for each user.

## 11) Security Concepts Used

- **CSPRNG** (cryptographically secure random generation)
- **Binary-safe key storage**
- **Input validation for key operations**

## 12) Common Beginner Mistakes

- Using predictable keys (manual text keys).
- Saving keys as plaintext in unsafe locations.
- Converting bytes incorrectly before decryption.

## 13) Summary Section

`key_management.py` handles core symmetric key lifecycle operations. Reliable key generation and storage are critical for secure communication.

---

## Project Storage Components Explained

### `keys/` folder and PEM files

`auth.py` stores persistent RSA keys here:

```text
keys/
├── hombo_private.pem
├── hombo_public.pem
├── combo_private.pem
└── combo_public.pem
```

- `.pem` = standard text format for cryptographic keys.
- Private keys stay secret.
- Public keys are shareable.

### `messages.json`

Stores encrypted message packages:

```json
{
  "sender": "hombo",
  "receiver": "combo",
  "encrypted_message": "hex...",
  "encrypted_aes_key": "hex...",
  "nonce": "hex...",
  "tag": "hex...",
  "message_hash": "sha256 hex...",
  "timestamp": "2026-05-06 13:20:11"
}
```

### Why Hex Encoding?

- Raw encrypted data is bytes.
- JSON supports text, not raw bytes.
- `.hex()` converts bytes to safe text for storage.
