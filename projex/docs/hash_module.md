# Hash Module Documentation

---

## 1) Module Title

`hash_module.py` - SHA-256 Hashing for Integrity

## 2) Purpose of the Module

Creates SHA-256 hashes so the system can detect if message content has been changed.

## 3) Why This Module is Important

- Encryption hides data, but hashing helps verify data integrity.
- Receiver can recompute hash and compare with stored hash.

## 4) Real-World Analogy

A hash is like a **digital fingerprint** of a message:
- Same person/message -> same fingerprint.
- Tiny change -> totally different fingerprint.

## 5) Cryptographic Concept

| Concept | Meaning |
|---|---|
| SHA-256 | Cryptographic hash function outputting 256 bits |
| Deterministic | Same input always gives same hash |
| Avalanche effect | Tiny input change causes huge output change |
| One-way | You cannot recover original text from hash |

## 6) Step-by-Step Workflow

1. Receive a text string.
2. Convert text to UTF-8 bytes.
3. Run `hashlib.sha256`.
4. Return hex digest (64 characters).

## 7) Functions Explained One-by-One

| Function | What it does | Returns |
|---|---|---|
| `hash_data(data)` | Hashes a string with SHA-256 | 64-character hex hash |

## 8) Input/Output Examples

| Input | SHA-256 Output (hex) |
|---|---|
| `Hello` | `185f8db32271fe25f561a6fc938b2e264306ec304eda518007d1764826381969` |
| `hello` | `2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824` |

### Small change -> huge difference

```text
Input A: "The quick brown fox"
Input B: "The quick brown fox!"
Only one character changed, but hash output changes drastically.
```

## 9) Example Code Snippet

```python
from hash_module import hash_data

h1 = hash_data("The quick brown fox")
h2 = hash_data("The quick brown fox!")
print(h1)
print(h2)
print(h1 == h2)  # False
```

## 10) How This Module Connects to Other Modules

- `integration.py` stores `message_hash` when sending a message.
- `integration.py` recomputes hash after decryption in inbox view.
- `auth.py` has its own password hashing function using SHA-256 too.

## 11) Security Concepts Used

- **Integrity**
- **Tamper detection**
- **Deterministic verification**

## 12) Common Beginner Mistakes

- Thinking hashing can be decrypted.
- Comparing hashes with different encodings or whitespace changes.
- Confusing hash with encryption key.

## 13) Summary Section

`hash_module.py` gives a lightweight way to verify message integrity. It does not hide data; it proves whether data stayed unchanged.

---

## Hashing vs Encryption vs Authentication Tag

| Feature | Hashing | Encryption | Auth Tag (AES-EAX) |
|---|---|---|---|
| Reversible | No | Yes (with key) | Not applicable |
| Main goal | Integrity | Confidentiality | Integrity + authenticity |
| Key required | Usually no (plain hash) | Yes | Generated from encryption key/mode |
| In this project | `hash_data()` for message check | AES/RSA for secrecy | `tag` from AES EAX |
