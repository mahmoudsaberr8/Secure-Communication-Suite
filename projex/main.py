"""
Main Module: Secure Communication Suite CLI

This module provides the command-line interface for the Secure Communication Suite.
It presents a menu-driven interface for users to:
- Register a new account
- Login to an existing account
- Send secure encrypted messages
- Exit the application

The CLI integrates with the authentication and integration modules to provide
a complete secure communication experience.
"""

# Import required functions from authentication module
from auth import register_user, login_user

# Import required functions from integration module
from integration import send_secure_message, view_inbox


# ============================================================================
# GLOBAL VARIABLES
# ============================================================================

# Track the currently logged-in user
logged_in_user = None


# ============================================================================
# MENU DISPLAY FUNCTIONS
# ============================================================================

def display_main_menu():
    """
    Display the main menu to the user.
    
    Shows available options:
    1. Register - Create a new account
    2. Login - Login to an existing account
    3. Send Secure Message - Send an encrypted message
    4. View Inbox - Read received messages
    5. Exit - Close the application
    
    Args:
        None
    
    Returns:
        None
    """
    print("\n")
    print("=" * 60)
    print("SECURE COMMUNICATION SUITE".center(60))
    print("=" * 60)
    print("\n1. Register")
    print("2. Login")
    print("3. Send Secure Message")
    print("4. View Inbox")
    print("5. Exit")
    print("\n" + "-" * 60)


def display_logged_in_status():
    """
    Display the current login status.
    
    Shows which user is currently logged in, or displays a message
    indicating that no user is logged in.
    
    Args:
        None
    
    Returns:
        None
    """
    if logged_in_user:
        print(f"\n✓ Currently logged in as: {logged_in_user}")
    else:
        print("\n⚠ No user logged in")


# ============================================================================
# MENU OPTION HANDLERS
# ============================================================================

def handle_register():
    """
    Handle user registration.
    
    Prompts the user for a username and password, then attempts to register
    a new account using the authentication module.
    
    Args:
        None
    
    Returns:
        None
    """
    print("\n" + "=" * 60)
    print("REGISTER NEW USER".center(60))
    print("=" * 60)
    
    try:
        # Get username from user
        username = input("\nEnter desired username: ").strip()
        
        # Validate username is not empty
        if not username:
            print("✗ Username cannot be empty")
            return
        
        # Get password from user
        password = input("Enter password: ").strip()
        
        # Validate password is not empty
        if not password:
            print("✗ Password cannot be empty")
            return
        
        # Attempt to register the user
        result = register_user(username, password)
        print(f"\n✓ {result}")
    
    except ValueError as e:
        print(f"\n✗ Registration failed: {str(e)}")
    except Exception as e:
        print(f"\n✗ Unexpected error: {str(e)}")


def handle_login():
    """
    Handle user login.
    
    Prompts the user for a username and password, then attempts to authenticate
    using the authentication module. If successful, stores the username globally.
    
    Args:
        None
    
    Returns:
        None
    """
    global logged_in_user
    
    print("\n" + "=" * 60)
    print("LOGIN".center(60))
    print("=" * 60)
    
    try:
        # Get username from user
        username = input("\nEnter username: ").strip()
        
        # Validate username is not empty
        if not username:
            print("✗ Username cannot be empty")
            return
        
        # Get password from user
        password = input("Enter password: ").strip()
        
        # Validate password is not empty
        if not password:
            print("✗ Password cannot be empty")
            return
        
        # Attempt to login
        login_result = login_user(username, password)
        
        if login_result:
            logged_in_user = username
            print(f"\n✓ Login successful!")
            print(f"✓ Welcome, {username}!")
        else:
            print(f"\n✗ Login failed: Invalid username or password")
    
    except Exception as e:
        print(f"\n✗ Login error: {str(e)}")


def handle_send_secure_message():
    """
    Handle sending a secure message.
    
    Checks if a user is logged in. If so, prompts for the receiver username
    and message content, then calls the secure communication module to encrypt
    and transmit the message.
    
    Args:
        None
    
    Returns:
        None
    """
    global logged_in_user
    
    # Check if user is logged in
    if not logged_in_user:
        print("\n" + "=" * 60)
        print("✗ Please login first to send a secure message")
        print("=" * 60)
        return
    
    print("\n" + "=" * 60)
    print("SEND SECURE MESSAGE".center(60))
    print("=" * 60)
    
    try:
        # Get receiver username
        receiver = input(f"\nEnter receiver's username: ").strip()
        
        # Validate receiver is not empty
        if not receiver:
            print("✗ Receiver username cannot be empty")
            return
        
        # Get message from user
        print("Enter your message (press Enter when done):")
        message = input("> ").strip()
        
        # Validate message is not empty
        if not message:
            print("✗ Message cannot be empty")
            return
        
        # Send secure message using integration module
        print("\nInitiating secure communication workflow...")
        result = send_secure_message(logged_in_user, receiver, message)
        
        # Display result summary
        print("\n" + "=" * 60)
        print("COMMUNICATION RESULT".center(60))
        print("=" * 60)
        print(f"\nFrom: {result['sender']}")
        print(f"To: {result['receiver']}")
        print(f"Stored at: {result['timestamp']}")
        print("\n✓ Secure message stored for receiver.")
    
    except Exception as e:
        print(f"\n✗ Error sending secure message: {str(e)}")


def handle_view_inbox():
    """
    Handle inbox viewing for the currently logged-in user.
    """
    global logged_in_user

    if not logged_in_user:
        print("\n" + "=" * 60)
        print("✗ Please login first to view your inbox")
        print("=" * 60)
        return

    print("\n" + "=" * 60)
    print("VIEW INBOX".center(60))
    print("=" * 60)

    try:
        view_inbox(logged_in_user)
    except Exception as e:
        print(f"\n✗ Error viewing inbox: {str(e)}")


def handle_exit():
    """
    Handle application exit.
    
    Displays an exit message and returns a flag to terminate the main loop.
    
    Args:
        None
    
    Returns:
        bool: True to exit the application
    """
    print("\n" + "=" * 60)
    print("Exiting Secure Communication Suite...")
    print("Thank you for using our secure messaging system!")
    print("=" * 60 + "\n")
    return True


# ============================================================================
# MAIN APPLICATION LOOP
# ============================================================================

def run_application():
    """
    Run the main application loop.
    
    Continuously displays the menu and processes user input until the user
    chooses to exit. This is the main entry point for the application.
    
    Args:
        None
    
    Returns:
        None
    """
    global logged_in_user
    
    print("\n" + "█" * 60)
    print("█" + "SECURE COMMUNICATION SUITE".center(58) + "█")
    print("█" * 60)
    
    # Main application loop
    while True:
        try:
            # Display menu and logged-in status
            display_main_menu()
            display_logged_in_status()
            
            # Get user choice
            choice = input("\nEnter your choice (1-5): ").strip()
            
            # Handle menu choices
            if choice == "1":
                # Register
                handle_register()
            
            elif choice == "2":
                # Login
                handle_login()
            
            elif choice == "3":
                # Send Secure Message
                handle_send_secure_message()
            
            elif choice == "4":
                # View Inbox
                handle_view_inbox()

            elif choice == "5":
                # Exit
                if handle_exit():
                    break
            
            else:
                # Invalid choice
                print(f"\n✗ Invalid choice. Please enter 1, 2, 3, 4, or 5.")
        
        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully
            print("\n\n✗ Application interrupted by user")
            print("Exiting Secure Communication Suite...")
            break
        
        except Exception as e:
            print(f"\n✗ Unexpected error: {str(e)}")
            print("Please try again.")


# ============================================================================
# APPLICATION ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    """
    Application entry point.
    
    Starts the Secure Communication Suite CLI when run as the main program.
    """
    run_application()
