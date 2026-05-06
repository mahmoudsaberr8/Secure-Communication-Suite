# GUI Module Documentation (Tkinter Frontend)

---

## 1) Module Title

`gui.py` - Tkinter graphical interface for Secure Communication Suite

## 2) Purpose of the Module

Provides a user-friendly interface so users can interact with secure messaging without command-line typing.

## 3) Why This Module is Important

- Improves usability and accessibility.
- Shows encryption workflow summaries to help learners.
- Reuses backend logic from secure modules.

## 4) Real-World Analogy

If backend modules are engine parts, `gui.py` is the dashboard and steering wheel.

## 5) Cryptographic Concept (if applicable)

No direct crypto implementation. It triggers backend cryptographic functions through button events.

## 6) Step-by-Step Workflow

1. App starts and builds UI sections.
2. User registers or logs in from left authentication panel.
3. Session label updates after login.
4. User enters receiver + message in bottom controls.
5. Presses "Send Message" to call secure integration backend.
6. Presses "View Inbox" to load and display decrypted inbox messages.

## 7) Functions Explained One-by-One

| Function group | Description |
|---|---|
| Layout methods (`_build_*`) | Build frames, labels, buttons, text areas |
| Helpers (`_set_status`, `_append_output`, `_update_session_ui`) | Keep UI responsive and informative |
| Event handlers (`handle_*`) | React to button clicks and call backend modules |

Important event handlers:
- `handle_register()`
- `handle_login()`
- `handle_send_message()`
- `handle_view_inbox()`
- `handle_logout()`
- `handle_exit()`

## 8) Input/Output Examples

| GUI Action | Backend Call |
|---|---|
| Click Register | `register_user(username, password)` |
| Click Login | `login_user(username, password)` |
| Click Send Message | `send_secure_message(sender, receiver, message)` |
| Click View Inbox | `view_inbox(logged_in_user)` |

## 9) Example Code Snippet

```python
# Start GUI
python gui.py
```

## 10) How This Module Connects to Other Modules

- `auth.py` for register/login.
- `integration.py` for send/inbox operations.
- Displays returned summaries and integrity status in output panel.

## 11) Security Concepts Used

- UI-level session checks before protected actions.
- Backend trust: all cryptographic decisions remain in backend modules.

## 12) Common Beginner Mistakes

- Assuming disabled buttons mean feature bug (often user is not logged in).
- Entering blank receiver/message.
- Confusing output log display with raw storage format.

## 13) Summary Section

`gui.py` is an event-driven visual client around the secure backend. It simplifies user interaction while preserving the same security model used by the CLI.

---

## Tkinter Layout Explanation

```text
Root Window
├── Top Header (title + logged-in label)
├── Middle Area
│   ├── Left: Authentication (Register/Login/Session)
│   └── Right: Output / Inbox display
├── Bottom: Secure Messaging controls (receiver, message, send/view)
└── Status Bar (current app state)
```

## Event-Driven Programming (Simple View)

- User clicks button -> handler runs -> handler validates input -> backend function called -> result shown in UI.
