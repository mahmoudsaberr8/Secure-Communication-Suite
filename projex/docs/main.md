# Main Module Documentation (CLI Controller)

---

## 1) Module Title

`main.py` - Command-Line Interface controller for Secure Communication Suite

## 2) Purpose of the Module

Provides a menu-driven terminal app that lets users register, login, send secure messages, and view inbox.

## 3) Why This Module is Important

- Gives users a simple way to use all backend security functions.
- Maintains session state (`logged_in_user`).
- Routes user actions to correct modules.

## 4) Real-World Analogy

`main.py` is like a receptionist that listens to requests and forwards each request to the right department.

## 5) Cryptographic Concept (if applicable)

This file does not implement crypto directly. It controls the flow that triggers crypto in `integration.py`.

## 6) Step-by-Step Workflow

1. Start app via `run_application()`.
2. Show menu and current login status.
3. User chooses option:
   - register
   - login
   - send secure message
   - view inbox
   - exit
4. Call corresponding handler function.
5. Repeat loop until exit.

## 7) Functions Explained One-by-One

| Function | Purpose |
|---|---|
| `display_main_menu()` | Prints available options |
| `display_logged_in_status()` | Shows current session user |
| `handle_register()` | Calls `auth.register_user()` |
| `handle_login()` | Calls `auth.login_user()` and sets session |
| `handle_send_secure_message()` | Calls `integration.send_secure_message()` |
| `handle_view_inbox()` | Calls `integration.view_inbox()` |
| `handle_exit()` | Exits cleanly |
| `run_application()` | Main loop and controller |

## 8) Input/Output Examples

| User Input | System Behavior |
|---|---|
| `1` | Prompts registration fields |
| `2` | Prompts login fields |
| `3` | Sends encrypted message (if logged in) |
| `4` | Shows decrypted inbox (if logged in) |
| `5` | Exits program |

## 9) Example Code Snippet

```python
# run from terminal
python main.py
```

Example flow:

```text
1) Register -> hombo
2) Login -> hombo
3) Send -> receiver combo, message "Hello"
4) View Inbox
5) Exit
```

## 10) How This Module Connects to Other Modules

- Imports from `auth.py`: registration and authentication.
- Imports from `integration.py`: sending and viewing messages.
- Acts as top-level application controller for CLI users.

## 11) Security Concepts Used

- Session awareness (requires login for protected actions).
- Input validation before calling secure operations.

## 12) Common Beginner Mistakes

- Trying to send message before login.
- Using empty username/password/message fields.
- Assuming CLI stores decrypted messages; it only displays them.

## 13) Summary Section

`main.py` is the command-line glue layer that makes the secure backend usable. It does not perform encryption itself but orchestrates secure actions safely.
