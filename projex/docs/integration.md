# Integration Module Documentation (Most Detailed)

---

## 1) Module Title

`integration.py` - Hybrid cryptography workflow and persistent secure messaging

## 2) Purpose of the Module

This is the orchestration layer that combines AES, RSA, hashing, authentication support, and storage into one complete secure message pipeline.

## 3) Why This Module is Important

- Individual crypto modules are useful, but disconnected.
- This module connects them into a full real application workflow.
- It also implements persistence (`messages.json`) and inbox retrieval.

## 4) Real-World Analogy

A secure courier service:
- Message content is locked in a fast safe (AES).
- Safe key is locked in receiver's personal lockbox (RSA).
- Package gets tamper fingerprint (hash/tag).
- Package is stored in secure warehouse (`messages.json`) until pickup.

## 5) Cryptographic Concept

| Concept | Role in this module |
|---|---|
| Hybrid cryptography | AES for data + RSA for AES key |
| Integrity verification | SHA-256 hash and AES-EAX tag |
| Key ownership | Receiver private key required to read message |
| Persistent encrypted inbox | Messages remain encrypted at rest |

## 6) Step-by-Step Workflow (Complete)

### Sender Side
1. User is authenticated in `main.py` or `gui.py`.
2. `send_secure_message(sender, receiver, message)` is called.
3. Generate fresh AES key (`generate_AES_key()`).
4. Encrypt plaintext message with AES-EAX:
   - get `encrypted_message`, `nonce`, `tag`.
5. Compute message hash using SHA-256 (`hash_data`).
6. Load receiver public RSA key from `keys/`.
7. Encrypt AES key with receiver public key (`encrypt_RSA`).
8. Convert binary outputs to hex text for JSON storage.
9. Save package in `messages.json` with timestamp.

### Receiver Side
1. User opens inbox via `view_inbox(username)`.
2. System reads all messages from `messages.json`.
3. Filter messages where `receiver == username`.
4. Load receiver private key from `keys/`.
5. For each message:
   - decode hex fields into bytes,
   - decrypt AES key with RSA private key,
   - decrypt message with AES key + nonce + tag,
   - recompute SHA-256 hash,
   - compare with stored hash.
6. Show message plus integrity status.

## 7) Functions Explained One-by-One

| Function | Purpose |
|---|---|
| `ensure_message_file()` | Creates `messages.json` if missing |
| `load_messages()` | Loads message list safely |
| `save_messages(messages)` | Persists encrypted packages |
| `send_secure_message(sender, receiver, message)` | Complete encrypt + package + store workflow |
| `view_inbox(username)` | Complete load + decrypt + verify workflow |

## 8) Input/Output Examples

### Sending

```python
send_secure_message("hombo", "combo", "Meet at 4 PM")
```

Result summary:

```python
{
  "sender": "hombo",
  "receiver": "combo",
  "timestamp": "2026-05-06 14:05:55"
}
```

### Stored encrypted package (`messages.json`)

```json
{
  "sender": "hombo",
  "receiver": "combo",
  "encrypted_message": "9f2b...",
  "encrypted_aes_key": "7ad1...",
  "nonce": "2bc0...",
  "tag": "11fa...",
  "message_hash": "42d8... (SHA-256)",
  "timestamp": "2026-05-06 14:05:55"
}
```

## 9) Example Code Snippet

```python
from integration import send_secure_message, view_inbox

send_secure_message("hombo", "combo", "Hello Combo, secure hello!")
messages = view_inbox("combo")
for m in messages:
    print(m["sender"], m["message"], m["integrity_verified"])
```

## 10) How This Module Connects to Other Modules

| Module | Integration usage |
|---|---|
| `aes_module.py` | Encrypt/decrypt message body |
| `rsa_module.py` | Encrypt/decrypt AES key |
| `hash_module.py` | Create and verify SHA-256 hash |
| `key_management.py` | Generate random AES key |
| `auth.py` | Load/create user RSA keys and users |
| `main.py` / `gui.py` | Call send/view operations from UI |

## 11) Security Concepts Used

- **Hybrid cryptography**
- **Defense in depth** (AES tag + SHA-256 hash checks)
- **Encrypted-at-rest messaging**
- **Per-user key ownership model**

## 12) Common Beginner Mistakes

- Thinking `messages.json` is plaintext-safe (it stores encrypted fields).
- Forgetting hex decode before decryption.
- Mixing sender and receiver key roles.
- Ignoring failed integrity checks.

## 13) Summary Section

`integration.py` is the heart of the system. It stitches all modules together into a secure, persistent inbox model where only intended receivers can decrypt message content and verify integrity.

---

## Full Secure Communication Diagram

```text
[Login OK]
    |
    v
Generate AES Key (random 16 bytes)
    |
    +--> Encrypt plaintext with AES-EAX ---> encrypted_message + nonce + tag
    |
    +--> Hash plaintext with SHA-256 ------> message_hash
    |
Load receiver public RSA key
    |
Encrypt AES key with RSA-OAEP
    |
Build encrypted package (hex fields + metadata)
    |
Store in messages.json
```

## Receiver Inbox Retrieval Diagram

```text
Read messages.json --> Filter receiver == current user
         |
Load receiver private RSA key
         |
For each package:
  hex -> bytes
  RSA decrypt encrypted_aes_key -> AES key
  AES decrypt encrypted_message -> plaintext
  SHA-256(plaintext) == stored message_hash ?
         |
   yes: show verified
   no : show integrity failed
```

## `messages.json`, `keys/`, and Inbox System Together

- `keys/` contains each user's long-term RSA keys.
- `messages.json` stores message packages encrypted with one-time AES keys.
- Inbox lookup uses username filter over persistent package list.
- Only user with matching private key can recover AES key and read message.
