"""
Improved Tkinter GUI for Secure Communication Suite.

This file only improves interface layout and usability.
All cryptographic and backend logic remains in existing modules.
"""

import tkinter as tk
from tkinter import messagebox, scrolledtext

from auth import login_user, register_user
from integration import send_secure_message, view_inbox


class SecureCommunicationGUI:
    """Beginner-friendly GUI wrapper around existing secure messaging backend."""

    def __init__(self, root):
        self.root = root
        self.root.title("Secure Communication Suite")
        self.root.geometry("1100x700")
        self.root.minsize(950, 620)

        # Track current authenticated user
        self.logged_in_user = None

        self._build_layout()
        self._update_session_ui()
        self._set_status("Ready")

    # ---------------------------------------------------------------------
    # UI BUILDING
    # ---------------------------------------------------------------------
    def _build_layout(self):
        """Build all visual sections: top, middle, bottom, and status bar."""
        self.root.grid_rowconfigure(1, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        self._build_top_header()
        self._build_main_content()
        self._build_bottom_controls()
        self._build_status_bar()

    def _build_top_header(self):
        """Top section with title and login indicator."""
        top_frame = tk.Frame(self.root, padx=16, pady=12)
        top_frame.grid(row=0, column=0, sticky="ew")
        top_frame.grid_columnconfigure(0, weight=1)

        title_label = tk.Label(
            top_frame,
            text="Secure Communication Suite",
            font=("Arial", 24, "bold"),
        )
        title_label.grid(row=0, column=0, sticky="w")

        self.session_label = tk.Label(
            top_frame,
            text="Logged in as: None",
            font=("Arial", 13),
        )
        self.session_label.grid(row=1, column=0, sticky="w", pady=(6, 0))

    def _build_main_content(self):
        """Middle section: left auth panel and right output/inbox panel."""
        middle_frame = tk.Frame(self.root, padx=16, pady=6)
        middle_frame.grid(row=1, column=0, sticky="nsew")
        middle_frame.grid_columnconfigure(1, weight=1)
        middle_frame.grid_rowconfigure(0, weight=1)

        self._build_auth_panel(middle_frame)
        self._build_output_panel(middle_frame)

    def _build_auth_panel(self, parent):
        """Left side authentication panel with register and login sections."""
        auth_panel = tk.LabelFrame(
            parent,
            text="Authentication",
            font=("Arial", 12, "bold"),
            padx=12,
            pady=12,
        )
        auth_panel.grid(row=0, column=0, sticky="nsw", padx=(0, 12))

        # Register section
        register_frame = tk.LabelFrame(auth_panel, text="Register", padx=10, pady=10)
        register_frame.pack(fill="x", pady=(0, 10))

        tk.Label(register_frame, text="Username", font=("Arial", 11)).pack(anchor="w")
        self.reg_username_entry = tk.Entry(register_frame, width=28, font=("Arial", 11))
        self.reg_username_entry.pack(fill="x", pady=(2, 8))

        tk.Label(register_frame, text="Password", font=("Arial", 11)).pack(anchor="w")
        self.reg_password_entry = tk.Entry(register_frame, show="*", width=28, font=("Arial", 11))
        self.reg_password_entry.pack(fill="x", pady=(2, 10))

        tk.Button(
            register_frame,
            text="Register",
            width=22,
            font=("Arial", 11),
            command=self.handle_register,
        ).pack()

        # Login section
        login_frame = tk.LabelFrame(auth_panel, text="Login", padx=10, pady=10)
        login_frame.pack(fill="x")

        tk.Label(login_frame, text="Username", font=("Arial", 11)).pack(anchor="w")
        self.login_username_entry = tk.Entry(login_frame, width=28, font=("Arial", 11))
        self.login_username_entry.pack(fill="x", pady=(2, 8))

        tk.Label(login_frame, text="Password", font=("Arial", 11)).pack(anchor="w")
        self.login_password_entry = tk.Entry(login_frame, show="*", width=28, font=("Arial", 11))
        self.login_password_entry.pack(fill="x", pady=(2, 10))

        tk.Button(
            login_frame,
            text="Login",
            width=22,
            font=("Arial", 11),
            command=self.handle_login,
        ).pack()

        # Session controls
        session_frame = tk.LabelFrame(auth_panel, text="Session", padx=10, pady=10)
        session_frame.pack(fill="x", pady=(10, 0))

        tk.Button(
            session_frame,
            text="Logout",
            width=22,
            font=("Arial", 11),
            command=self.handle_logout,
        ).pack(pady=(0, 8))

        tk.Button(
            session_frame,
            text="Exit Application",
            width=22,
            font=("Arial", 11),
            command=self.handle_exit,
        ).pack()

    def _build_output_panel(self, parent):
        """Right side output panel for logs and inbox view."""
        output_panel = tk.LabelFrame(
            parent,
            text="Output / Inbox",
            font=("Arial", 12, "bold"),
            padx=10,
            pady=10,
        )
        output_panel.grid(row=0, column=1, sticky="nsew")
        output_panel.grid_rowconfigure(1, weight=1)
        output_panel.grid_columnconfigure(0, weight=1)

        heading = tk.Label(
            output_panel,
            text="Events, encryption summaries, and inbox messages",
            font=("Arial", 11),
        )
        heading.grid(row=0, column=0, sticky="w", pady=(0, 8))

        self.output_area = scrolledtext.ScrolledText(
            output_panel,
            wrap=tk.WORD,
            font=("Courier New", 11),
        )
        self.output_area.grid(row=1, column=0, sticky="nsew")
        self._append_output("Welcome. Register or login to start using the app.")

    def _build_bottom_controls(self):
        """Bottom section for secure message actions."""
        bottom_frame = tk.LabelFrame(
            self.root,
            text="Secure Messaging Controls",
            font=("Arial", 12, "bold"),
            padx=16,
            pady=12,
        )
        bottom_frame.grid(row=2, column=0, sticky="ew", padx=16, pady=(6, 8))
        bottom_frame.grid_columnconfigure(1, weight=1)

        tk.Label(bottom_frame, text="Receiver Username", font=("Arial", 11)).grid(
            row=0, column=0, sticky="w", padx=(0, 10), pady=(0, 6)
        )
        self.receiver_entry = tk.Entry(bottom_frame, font=("Arial", 11))
        self.receiver_entry.grid(row=0, column=1, sticky="ew", pady=(0, 6))

        tk.Label(bottom_frame, text="Message", font=("Arial", 11)).grid(
            row=1, column=0, sticky="nw", padx=(0, 10)
        )
        self.message_text = tk.Text(bottom_frame, height=5, font=("Arial", 11))
        self.message_text.grid(row=1, column=1, sticky="ew")

        buttons_row = tk.Frame(bottom_frame, pady=8)
        buttons_row.grid(row=2, column=0, columnspan=2, sticky="w")

        self.send_btn = tk.Button(
            buttons_row,
            text="Send Message",
            width=16,
            font=("Arial", 11),
            command=self.handle_send_message,
        )
        self.send_btn.pack(side="left", padx=(0, 8))

        self.inbox_btn = tk.Button(
            buttons_row,
            text="View Inbox",
            width=16,
            font=("Arial", 11),
            command=self.handle_view_inbox,
        )
        self.inbox_btn.pack(side="left", padx=(0, 8))

        tk.Button(
            buttons_row,
            text="Clear Output",
            width=16,
            font=("Arial", 11),
            command=self.handle_clear_output,
        ).pack(side="left")

    def _build_status_bar(self):
        """Bottom status bar to show current UI state."""
        self.status_var = tk.StringVar(value="Ready")
        status_bar = tk.Label(
            self.root,
            textvariable=self.status_var,
            bd=1,
            relief=tk.SUNKEN,
            anchor="w",
            padx=8,
            pady=4,
            font=("Arial", 10),
        )
        status_bar.grid(row=3, column=0, sticky="ew")

    # ---------------------------------------------------------------------
    # HELPER METHODS
    # ---------------------------------------------------------------------
    def _set_status(self, text):
        """Update bottom status bar text."""
        self.status_var.set(text)

    def _append_output(self, text):
        """Append a single line to output area."""
        self.output_area.insert(tk.END, text + "\n")
        self.output_area.see(tk.END)

    def _append_separator(self):
        """Add a clean visual separator in output area."""
        self._append_output("=" * 64)

    def _clear_output(self):
        """Remove all output text."""
        self.output_area.delete("1.0", tk.END)

    def _update_session_ui(self):
        """Refresh session label and login-dependent controls."""
        user = self.logged_in_user if self.logged_in_user else "None"
        self.session_label.config(text=f"Logged in as: {user}")

        # Disable messaging controls until login
        state = tk.NORMAL if self.logged_in_user else tk.DISABLED
        self.send_btn.config(state=state)
        self.inbox_btn.config(state=state)
        self.receiver_entry.config(state=state)
        self.message_text.config(state=state)

    def _require_login(self):
        """Show warning when user tries protected action without login."""
        if not self.logged_in_user:
            messagebox.showwarning("Login Required", "Please login first.")
            self._set_status("Please login first")
            return False
        return True

    # ---------------------------------------------------------------------
    # EVENT HANDLERS
    # ---------------------------------------------------------------------
    def handle_register(self):
        """Register a new account using existing auth.register_user()."""
        username = self.reg_username_entry.get().strip()
        password = self.reg_password_entry.get().strip()

        if not username:
            messagebox.showerror("Input Error", "Username cannot be empty.")
            self._set_status("Registration failed: empty username")
            return
        if not password:
            messagebox.showerror("Input Error", "Password cannot be empty.")
            self._set_status("Registration failed: empty password")
            return

        try:
            result = register_user(username, password)
            self._append_separator()
            self._append_output(f"[REGISTER] {result}")
            self._set_status("Registration successful")
            messagebox.showinfo("Registration", result)
        except Exception as error:
            self._append_output(f"[ERROR][REGISTER] {error}")
            self._set_status("Registration failed")
            messagebox.showerror("Registration Failed", str(error))

    def handle_login(self):
        """Login with existing auth.login_user()."""
        username = self.login_username_entry.get().strip()
        password = self.login_password_entry.get().strip()

        if not username:
            messagebox.showerror("Input Error", "Username cannot be empty.")
            self._set_status("Login failed: empty username")
            return
        if not password:
            messagebox.showerror("Input Error", "Password cannot be empty.")
            self._set_status("Login failed: empty password")
            return

        try:
            if login_user(username, password):
                self.logged_in_user = username
                self._update_session_ui()
                self._append_separator()
                self._append_output(f"[LOGIN] Logged in as {username}")
                self._set_status(f"Logged in as {username}")
                messagebox.showinfo("Login Successful", f"Welcome, {username}!")
            else:
                self._append_output("[ERROR][LOGIN] Invalid username or password")
                self._set_status("Login failed")
                messagebox.showerror("Login Failed", "Invalid username or password.")
        except Exception as error:
            self._append_output(f"[ERROR][LOGIN] {error}")
            self._set_status("Login error")
            messagebox.showerror("Login Error", str(error))

    def handle_send_message(self):
        """Send secure message with integration.send_secure_message()."""
        if not self._require_login():
            return

        receiver = self.receiver_entry.get().strip()
        message = self.message_text.get("1.0", tk.END).strip()

        if not receiver:
            messagebox.showerror("Input Error", "Receiver username cannot be empty.")
            self._set_status("Send failed: empty receiver")
            return
        if not message:
            messagebox.showerror("Input Error", "Message cannot be empty.")
            self._set_status("Send failed: empty message")
            return

        try:
            result = send_secure_message(self.logged_in_user, receiver, message)

            # Keep output educational and simple.
            self._append_separator()
            self._append_output("[SEND] Secure message stored successfully")
            self._append_output(f"From: {result['sender']}")
            self._append_output(f"To: {result['receiver']}")
            self._append_output(f"Stored at: {result['timestamp']}")
            self._append_output("Encryption summary:")
            self._append_output("  - AES key generated")
            self._append_output("  - Message encrypted with AES-128 EAX")
            self._append_output("  - AES key encrypted with receiver RSA public key")
            self._append_output("  - Encrypted package saved in messages.json")

            self.message_text.delete("1.0", tk.END)
            self._set_status("Message sent successfully")
            messagebox.showinfo("Success", "Secure message sent successfully.")
        except Exception as error:
            self._append_output(f"[ERROR][SEND] {error}")
            self._set_status("Failed to send message")
            messagebox.showerror("Send Error", str(error))

    def handle_view_inbox(self):
        """Load decrypted inbox with integration.view_inbox()."""
        if not self._require_login():
            return

        try:
            inbox = view_inbox(self.logged_in_user)
            self._clear_output()
            self._append_output(f"Inbox for {self.logged_in_user}")
            self._append_separator()

            if not inbox:
                self._append_output("No messages found.")
            else:
                for msg in inbox:
                    integrity = "VERIFIED" if msg.get("integrity_verified") else "FAILED"
                    text = msg.get("message") or "(Unable to decrypt)"
                    self._append_output("================================")
                    self._append_output(f"From: {msg.get('sender', 'Unknown')}")
                    self._append_output(f"Time: {msg.get('timestamp', 'Unknown')}")
                    self._append_output(f"Integrity: {integrity}")
                    self._append_output("--------------------------------")
                    self._append_output("")
                    self._append_output(text)
                    self._append_output("")

            self._set_status("Inbox loaded")
            messagebox.showinfo("Inbox", "Inbox loaded successfully.")
        except Exception as error:
            self._append_output(f"[ERROR][INBOX] {error}")
            self._set_status("Failed to load inbox")
            messagebox.showerror("Inbox Error", str(error))

    def handle_logout(self):
        """End current session and disable protected controls."""
        if not self.logged_in_user:
            messagebox.showinfo("Logout", "No user is currently logged in.")
            self._set_status("No active session")
            return

        username = self.logged_in_user
        self.logged_in_user = None
        self._update_session_ui()

        self._append_separator()
        self._append_output(f"[LOGOUT] {username} logged out successfully.")
        self._set_status("Logged out successfully")
        messagebox.showinfo("Logout", "Logged out successfully.")

    def handle_clear_output(self):
        """Clear output display area."""
        self._clear_output()
        self._append_output("Output cleared.")
        self._set_status("Output cleared")

    def handle_exit(self):
        """Ask for confirmation before closing app."""
        if messagebox.askyesno("Exit", "Are you sure you want to exit the application?"):
            self.root.destroy()


def main():
    """Application entry point."""
    root = tk.Tk()
    SecureCommunicationGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
