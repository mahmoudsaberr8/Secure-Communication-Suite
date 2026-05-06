"""
Integration module for persistent secure messaging workflows.
"""

import json
import os
from datetime import datetime

from aes_module import decrypt_AES, encrypt_AES
from auth import generate_user_rsa_keys, load_public_key, load_private_key, load_users
from hash_module import hash_data
from key_management import generate_AES_key
from rsa_module import decrypt_RSA, encrypt_RSA

MESSAGES_FILE = "messages.json"


def ensure_message_file():
    """Create `messages.json` if it does not already exist."""
    if not os.path.exists(MESSAGES_FILE):
        with open(MESSAGES_FILE, "w", encoding="utf-8") as file:
            json.dump([], file, indent=4)


def load_messages():
    """Load messages from storage safely."""
    ensure_message_file()
    try:
        with open(MESSAGES_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
        if isinstance(data, list):
            return data
        return []
    except (json.JSONDecodeError, OSError):
        return []


def save_messages(messages):
    """Persist all encrypted messages to storage."""
    ensure_message_file()
    with open(MESSAGES_FILE, "w", encoding="utf-8") as file:
        json.dump(messages, file, indent=4)


def send_secure_message(sender, receiver, message):
    """
    Encrypt a message and store it persistently for the receiver.
    """
    if not sender or not receiver:
        raise ValueError("Sender and receiver are required")
    if not message:
        raise ValueError("Message cannot be empty")

    # Encrypt message payload with a fresh AES key.
    aes_key = generate_AES_key()
    encrypted_message, nonce, tag = encrypt_AES(message, aes_key)
    message_hash = hash_data(message)

    # Encrypt AES key using receiver's persistent RSA public key.
    try:
        receiver_public_key = load_public_key(receiver)
    except FileNotFoundError:
        # Compatibility path for legacy users that existed before key persistence.
        registered_users = load_users()
        if receiver not in registered_users:
            raise ValueError(f"Receiver '{receiver}' is not registered")
        generate_user_rsa_keys(receiver)
        receiver_public_key = load_public_key(receiver)
    encrypted_aes_key = encrypt_RSA(aes_key, receiver_public_key)

    encrypted_package = {
        "sender": sender,
        "receiver": receiver,
        "encrypted_message": encrypted_message.hex(),
        "encrypted_aes_key": encrypted_aes_key.hex(),
        "nonce": nonce.hex(),
        "tag": tag.hex(),
        "message_hash": message_hash,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }

    all_messages = load_messages()
    all_messages.append(encrypted_package)
    save_messages(all_messages)

    print("✓ Message stored successfully")
    return {
        "sender": sender,
        "receiver": receiver,
        "timestamp": encrypted_package["timestamp"],
    }


def view_inbox(username):
    """
    Load, decrypt, and display all messages for a specific user.
    """
    if not username:
        raise ValueError("Username is required")

    messages = load_messages()
    inbox = [item for item in messages if item.get("receiver") == username]

    if not inbox:
        print("No messages found.")
        return []

    try:
        private_key = load_private_key(username)
    except FileNotFoundError:
        registered_users = load_users()
        if username not in registered_users:
            raise ValueError(f"User '{username}' is not registered")
        generate_user_rsa_keys(username)
        private_key = load_private_key(username)
    displayed_messages = []

    print("\n" + "=" * 60)
    print(f"INBOX FOR {username}".center(60))
    print("=" * 60)

    for index, item in enumerate(inbox, start=1):
        try:
            encrypted_aes_key = bytes.fromhex(item["encrypted_aes_key"])
            encrypted_message = bytes.fromhex(item["encrypted_message"])
            nonce = bytes.fromhex(item["nonce"])
            tag = bytes.fromhex(item["tag"])

            decrypted_aes_key = decrypt_RSA(encrypted_aes_key, private_key)
            decrypted_message = decrypt_AES(
                encrypted_message,
                decrypted_aes_key,
                nonce,
                tag,
            )

            recalculated_hash = hash_data(decrypted_message)
            integrity_ok = recalculated_hash == item.get("message_hash")

            print(f"\nMessage #{index}")
            print(f"From: {item.get('sender', 'Unknown')}")
            print(f"Time: {item.get('timestamp', 'Unknown')}")
            print(f"Message: {decrypted_message}")
            print(f"Integrity: {'✓ Verified' if integrity_ok else '✗ Failed'}")

            displayed_messages.append(
                {
                    "sender": item.get("sender"),
                    "timestamp": item.get("timestamp"),
                    "message": decrypted_message,
                    "integrity_verified": integrity_ok,
                }
            )
        except (KeyError, ValueError, TypeError) as error:
            # Continue showing remaining messages even if one entry is malformed.
            print(f"\nMessage #{index} could not be decrypted: {error}")
            displayed_messages.append(
                {
                    "sender": item.get("sender"),
                    "timestamp": item.get("timestamp"),
                    "message": None,
                    "integrity_verified": False,
                }
            )

    return displayed_messages
