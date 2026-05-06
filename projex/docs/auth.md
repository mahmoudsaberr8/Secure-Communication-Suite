# Authentication Module Documentation

---

## 1) Module Title

`auth.py` - User registration, login, and RSA key provisioning

## 2) Purpose of the Module

Controls who can access the system and prepares each user's RSA key pair.

## 3) Why This Module is Important

- Prevents unauthorized use.
- Stores hashed passwords instead of plaintext passwords.
- Creates user-specific persistent key pairs required by secure messaging.

## 4) Real-World Analogy

Authentication is like the front desk of a secure building:
- You verify identity before giving access.
- You do not store raw passwords; you store secure verification data.

## 5) Cryptographic Concept

| Concept | Meaning |
|---|---|
| Password hashing | Converts password to non-reversible hash |
| SHA-256 | Hash function used for stored passwords |
| RSA key pair per user | Enables user-level secure key exchange |

## 6) Step-by-Step Workflow

### Registration
1. User enters username and password.
2. System validates non-empty input.
3. Password is hashed with SHA-256.
4. Username + hash are saved in `users.json`.
5. RSA key pair is generated and saved in `keys/`.

### Login
1. User enters credentials.
2. System loads `users.json`.
3. Password is hashed again.
4. Hash is compared with stored value.
5. On success, session can continue to send/view messages.

## 7) Functions Explained One-by-One

| Function | What it does |
|---|---|
| `hash_password(password)` | SHA-256 hash for password |
| `load_users()` / `save_users()` | Read/write user data in JSON |
| `generate_user_rsa_keys(username)` | Create persistent RSA key files |
| `load_public_key(username)` | Load user's public key from PEM |
| `load_private_key(username)` | Load user's private key from PEM |
| `register_user(username, password)` | Register account + create keys |
| `login_user(username, password)` | Validate credentials |

## 8) Input/Output Examples

| Input | Output |
|---|---|
| `register_user("combo", "Pass123")` | success message |
| `login_user("combo", "Pass123")` | `True` |
| `login_user("combo", "wrong")` | `False` |

## 9) Example Code Snippet

```python
from auth import register_user, login_user

print(register_user("hombo", "StrongPass!2026"))
print(login_user("hombo", "StrongPass!2026"))  # True
```

## 10) How This Module Connects to Other Modules

- `main.py` and `gui.py` call `register_user()` and `login_user()`.
- `integration.py` depends on `load_public_key()` and `load_private_key()`.
- RSA keys generated here are later used to encrypt/decrypt AES keys.

## 11) Security Concepts Used

- **Credential hashing**
- **Access control**
- **Private/public key ownership per account**

## 12) Common Beginner Mistakes

- Storing raw passwords (never do this).
- Assuming hashing is same as encryption.
- Sharing private key files.
- Not handling missing/corrupt user files safely.

## 13) Summary Section

`auth.py` is both identity manager and key-provisioning layer. It ensures only valid users access secure communication features while preparing the cryptographic identity each user needs.

---

## Why Plaintext Passwords Are Dangerous

- If file leaks, attacker sees all passwords instantly.
- Users often reuse passwords across websites.
- Hashing reduces direct exposure risk.

### `users.json` Structure

```json
{
  "hombo": "a4f4...sha256...",
  "combo": "7c2d...sha256..."
}
```

### Login Workflow Diagram

```text
User enters username/password
        |
        v
Load users.json
        |
        v
Hash entered password with SHA-256
        |
        v
Compare with stored hash
   |              |
 match          no match
   |              |
 Login OK      Login Failed
```
