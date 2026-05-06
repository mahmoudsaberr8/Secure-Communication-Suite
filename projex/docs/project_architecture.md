# Secure Communication Suite - Complete Project Architecture

---

## 1) Module Title

`project_architecture.md` - Full system-level technical documentation

## 2) Purpose of the Module

This document explains the entire architecture: modules, data flow, cryptographic flow, storage layout, and user-to-user communication lifecycle.

## 3) Why This Module is Important

- Helps beginners see the "big picture".
- Shows how each module has a specific role.
- Clarifies how security is enforced across the whole project.

## 4) Real-World Analogy

Imagine a secure post office:
- Identity desk (authentication),
- lockbox department (AES),
- key-exchange room (RSA),
- tamper lab (hashing),
- warehouse (`messages.json`),
- user counters (CLI/GUI).

## 5) Cryptographic Concepts Used Across Project

| Concept | Used for | Module(s) |
|---|---|---|
| AES-128 EAX | Fast secure message encryption | `aes_module.py`, `integration.py` |
| RSA-2048 OAEP | Secure AES key transport | `rsa_module.py`, `auth.py`, `integration.py` |
| SHA-256 | Integrity checks + password hashing | `hash_module.py`, `auth.py`, `integration.py` |
| Hybrid crypto | AES + RSA combined | `integration.py` |
| Authentication | User identity control | `auth.py`, `main.py`, `gui.py` |

## 6) Folder Structure

```text
projex/
├── aes_module.py
├── rsa_module.py
├── hash_module.py
├── key_management.py
├── auth.py
├── integration.py
├── main.py
├── gui.py
├── users.json
├── messages.json
├── keys/
│   ├── <username>_private.pem
│   └── <username>_public.pem
└── docs/
    └── (all module docs)
```

## 7) Architecture Diagram

```text
             +---------------------+
             |   CLI (main.py)     |
             +----------+----------+
                        |
                        |
             +----------v----------+
             |   GUI (gui.py)      |
             +----------+----------+
                        |
                        v
              +--------------------+
              |   auth.py          |
              | users + RSA keys   |
              +----------+---------+
                         |
                         v
               +-------------------+
               | integration.py    |
               | workflow engine   |
               +--+------+-----+---+
                  |      |     |
      +-----------+   +--+--+  +-----------+
      |               |     |              |
      v               v     v              v
 aes_module.py   rsa_module.py  hash_module.py  key_management.py
      |               |            |              |
      +---------------+------------+--------------+
                              |
                              v
                     messages.json + keys/
```

## 8) Full Communication Flow (Step-by-Step)

1. User registers and login succeeds.
2. RSA key pair exists in `keys/` for each user.
3. Sender writes plaintext message.
4. System generates one-time AES key.
5. System encrypts plaintext with AES-EAX -> ciphertext, nonce, tag.
6. System hashes plaintext with SHA-256.
7. System encrypts AES key using receiver public RSA key.
8. System stores encrypted package in `messages.json`.
9. Receiver opens inbox.
10. Receiver private RSA key decrypts AES key.
11. AES key decrypts ciphertext into plaintext.
12. Hash is recomputed and compared -> integrity status shown.

## 9) Example Scenario: `hombo -> combo`

```text
hombo logs in
hombo sends: "Hi combo"
system creates AES key K1
AES(K1) encrypts message
RSA(combo_public) encrypts K1
package saved in messages.json

combo logs in
combo opens inbox
RSA(combo_private) decrypts K1
AES(K1) decrypts message
SHA-256 check verifies integrity
combo reads "Hi combo"
```

## 10) How Multiple Terminals Communicate

If two terminals run the app:
- They do not directly connect over network.
- They communicate indirectly through shared persistent files:
  - `users.json` for accounts,
  - `keys/` for key pairs,
  - `messages.json` for encrypted inbox data.

One terminal can send a message; another terminal (same project files) can later retrieve/decrypt it as receiver.

## 11) Persistent Encrypted Inbox System

- Messages stay in `messages.json` across app restarts.
- Stored content is encrypted/encoded (hex fields), not plaintext.
- Inbox view filters by receiver username.
- Failed decrypt/verify entries are handled safely and do not crash all messages.

## 12) Security Model Summary

| Security Goal | Mechanism |
|---|---|
| Confidentiality | AES message encryption + RSA key protection |
| Integrity | AES-EAX tag + SHA-256 message hash |
| Authentication | Password-based login (hashed storage) |
| Persistence | JSON + PEM file-based storage |
| Access separation | Receiver private key required for decryption |

## 13) Common Beginner Mistakes

- Thinking encrypted JSON fields are readable without decryption.
- Sharing private PEM files.
- Confusing hash with encryption.
- Forgetting that RSA is for key exchange, not large messages.

## 14) Summary Section

The Secure Communication Suite follows a practical hybrid-crypto architecture:
- authenticate user,
- encrypt message with AES,
- encrypt AES key with RSA,
- verify integrity with hash and tag,
- store encrypted packages persistently,
- decrypt only in receiver context.

This design mirrors core ideas used in real secure systems, but in a beginner-friendly implementation.
