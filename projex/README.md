# Secure Communication Suite: A Cryptography Application in Python

![Status](https://img.shields.io/badge/Status-Complete-brightgreen)
![Python](https://img.shields.io/badge/Python-3.6+-blue)
![Security](https://img.shields.io/badge/Focus-Cryptography-critical)

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Features](#features)
3. [Persistent Messaging System](#persistent-messaging-system)
4. [RSA Key Management](#rsa-key-management)
5. [System Architecture](#system-architecture)
6. [How Communication Works](#how-communication-works)
7. [Technologies Used](#technologies-used)
8. [Installation](#installation)
9. [How to Run](#how-to-run)
10. [Example Workflow (Two Terminals)](#example-workflow-two-terminals)
11. [Security Concepts](#security-concepts)
12. [Project Structure](#project-structure)
13. [Future Improvements](#future-improvements)
14. [License and Disclaimer](#license-and-disclaimer)

---

## Project Overview

The **Secure Communication Suite** is a Python-based cybersecurity project that demonstrates how modern cryptographic techniques can be combined into a practical secure messaging system.

This project has been upgraded from a simple in-memory communication simulation into a **persistent, multi-user secure messaging application** with inbox functionality.

### What is new in this architecture?

- **Persistent encrypted messaging**: encrypted messages are saved to `messages.json`.
- **Inbox functionality**: users can log in and view messages addressed to them.
- **Multi-user communication**: users can securely send messages to other registered users.
- **Cross-session communication**: messages persist after program exit and remain available across multiple terminals and future runs.

In other words, when a sender transmits a message, the encrypted package is stored securely in `messages.json`, and the intended receiver can retrieve and decrypt it later using their private key.

---

## Features

### Core cryptographic features

- AES-128 encryption (EAX mode)
- RSA-2048 key exchange (OAEP)
- SHA-256 integrity verification
- Hybrid cryptography (AES for data, RSA for key exchange)
- Authenticated encryption through AES-EAX

### System and persistence features

- Authentication system (user registration and login)
- Persistent encrypted message storage
- Inbox system for reading received messages
- Multi-user communication
- RSA key persistence per user
- Secure message retrieval
- Communication between multiple terminals
- JSON-based encrypted message storage

---

## Persistent Messaging System

The application now includes a **persistent inbox model** built around `messages.json`.

- Every secure message is stored as an encrypted package in `messages.json`.
- Messages remain available even after the application is closed.
- A user can log in later and still read previously received messages.
- Multiple terminals can communicate through the same shared JSON storage file.

### How persistence stays secure

- The stored payload contains encrypted fields (`encrypted_message`, `encrypted_aes_key`, `nonce`, `tag`, and `message_hash`).
- Only the intended receiver can decrypt the AES session key using their RSA private key.
- After decryption, integrity is re-verified using SHA-256.

---

## RSA Key Management

Each user receives a **permanent RSA key pair** during registration.

- Keys are generated once and reused on future logins.
- Keys are stored in the `keys/` directory.

Example key files:

```text
keys/hombo_private.pem
keys/hombo_public.pem
```

### Key roles

- **Public key**: used by senders to encrypt the AES key for that user.
- **Private key**: used by the receiver to decrypt the AES key and recover the plaintext message.

This design enables secure message retrieval across program restarts without regenerating identity keys each time.

---

## System Architecture

### High-level architecture flow

```text
User
  ↓
Main CLI (main.py)
  ↓
Integration Layer (integration.py)
  ↓
Message Storage (messages.json)
  ↓
Cryptographic Modules (AES / RSA / SHA-256)
```

### Persistent key store

- The `keys/` directory stores each user's persistent RSA key pair.
- The integration layer loads receiver public keys for encryption and receiver private keys for inbox decryption.

### Main modules

| Module | Responsibility |
|---|---|
| `main.py` | CLI menu, user session handling, send and inbox actions |
| `integration.py` | Orchestrates encryption, storage, decryption, and inbox display |
| `auth.py` | User registration/login and persistent RSA key provisioning |
| `aes_module.py` | AES-128 EAX encryption/decryption |
| `rsa_module.py` | RSA-2048 OAEP encryption/decryption |
| `hash_module.py` | SHA-256 hashing for integrity verification |
| `key_management.py` | AES key generation utility |

---

## How Communication Works

End-to-end message lifecycle:

1. User registers.
2. RSA keys are generated for that user.
3. User logs in.
4. Sender writes a message for a receiver.
5. A fresh AES key is generated.
6. Message is encrypted using AES.
7. AES key is encrypted using the receiver's RSA public key.
8. Encrypted package is stored in `messages.json`.
9. Receiver logs in later.
10. Receiver opens inbox.
11. Receiver decrypts AES key using private RSA key.
12. Receiver decrypts message using recovered AES key.
13. Integrity is verified using SHA-256 hash comparison.

This is a classic hybrid cryptography workflow with persistence added for real inbox behavior.

---

## Technologies Used

- **Python 3.6+**
- **PyCryptodome** for AES and RSA primitives
- **hashlib** for SHA-256 hashing
- **json** for persistent data storage
- **os / datetime** for filesystem and timestamp handling

---

## Installation

### 1) Confirm Python

```bash
python3 --version
```

### 2) Install dependencies

```bash
pip3 install pycryptodome
```

### 3) Open project directory

```bash
cd "/path/to/projex"
```

---

## How to Run

### Single terminal startup

```bash
python3 main.py
```

### Multi-terminal usage (recommended for demonstration)

Open two terminals in the same project folder.

**Terminal 1**

```bash
python3 main.py
```

**Terminal 2**

```bash
python3 main.py
```

### Demonstration steps

1. Register multiple users (for example, `hombo` and `combo`).
2. Login as sender in Terminal 1.
3. Send a secure message to receiver.
4. Login as receiver in Terminal 2.
5. Choose **View Inbox** to retrieve and decrypt messages.

Communication works because both terminals read and write the same persistent encrypted storage (`messages.json`) and use persistent RSA keys in `keys/`.

---

## Example Workflow (Two Terminals)

### Terminal 1 (sender)

- Login as `hombo`
- Choose **Send Secure Message**
- Send message to `combo`

### Terminal 2 (receiver)

- Login as `combo`
- Choose **View Inbox**
- Read decrypted message and integrity status

Result: message is sent in one terminal, stored encrypted in `messages.json`, and later decrypted by the receiver in another terminal session.

---

## Security Concepts

### Confidentiality

Plaintext is encrypted with AES-128, so stored/transmitted content is unreadable without the AES key.

### Integrity

SHA-256 hash is generated from the original plaintext and verified after decryption to detect tampering.

### Authentication

Users must register and login; passwords are stored as SHA-256 hashes rather than plaintext.

### Persistent key management

Each user has durable RSA keys in `keys/`, enabling secure decryption across sessions.

### Hybrid cryptography

AES encrypts message content efficiently; RSA encrypts the AES key securely.

### Secure key exchange

The sender encrypts the AES key with receiver public key, ensuring only the receiver private key can recover it.

### Encrypted message storage

`messages.json` stores encrypted payload elements, not plaintext messages.

---

## Project Structure

```text
project/
│── aes_module.py
│── rsa_module.py
│── hash_module.py
│── key_management.py
│── auth.py
│── integration.py
│── main.py
│── messages.json
│── users.json
│── keys/
│   ├── hombo_private.pem
│   ├── hombo_public.pem
│── README.md
```

---

## Future Improvements

- Socket/network communication for distributed clients
- Real-time chat support
- Database integration for scalable storage
- GUI-based client interface
- Digital signatures for sender non-repudiation
- End-to-end encryption enhancements and metadata hardening

---

## License and Disclaimer

This project is built for educational and demonstration purposes in cryptography and cybersecurity.

- It uses strong standard algorithms (AES, RSA, SHA-256).
- It is not positioned as a production-hardened secure messaging platform.
- For production systems, use audited protocols, hardened key management, formal threat modeling, and professional security review.

---

**Last Updated:** May 6, 2026  
**Project Status:** Complete and presentation-ready
