import os
import json
import getpass
import secrets
import string
import passlib

FILENAME = "passwords.enc"
MASTER_PASSWORD = None

def load_data():
    """Load the password vault data from the encrypted file."""
    global MASTER_PASSWORD
    if os.path.exists(FILENAME):
        if not MASTER_PASSWORD:
            MASTER_PASSWORD = getpass.getpass("Enter master password: ")
        try:
            data_str = passlib.decrypt_with_key(FILENAME, MASTER_PASSWORD)
            return json.loads(data_str)
        except json.JSONDecodeError:
            print("File corrupted! Cannot parse JSON.")
            return {"passvault": []}
        except (ValueError, KeyError):
            print("Wrong master password or file corrupted!")
            return {"passvault": []}
    return {"passvault": []}

def save_data(data):
    """Save the password vault data to the encrypted file."""
    if MASTER_PASSWORD:
        data_str = json.dumps(data, indent=4)
        passlib.encrypt_with_key(FILENAME, MASTER_PASSWORD, data_str)

def generate_password(length=12):
    """Generate a random password of specified length."""
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(secrets.choice(chars) for _ in range(length))

def add_password(data):
    """Add a new password entry to the vault."""
    title = input("Title: ").strip()
    if not title:
        print("Title cannot be empty!")
        return
    username = input("Username (optional): ")
    password = input("Password (leave empty to generate): ")
    if not password:
        password = generate_password()
        print(f"Generated password: {password}")
    data["passvault"].append({title: {"username": username, "password": password}})
    print("Password added.")

def list_entries(data):
    """List all password entries in the vault."""
    if not data["passvault"]:
        print("No passwords stored.")
        return
    for i, entry in enumerate(data["passvault"], 1):
        print(f"{i}. {list(entry.keys())[0]}")

def display_password(data):
    """Display the username and password for a specific entry."""
    title = input("Title to view: ")
    for entry in data["passvault"]:
        if title in entry:
            print(f"Username: {entry[title]['username']}")
            print(f"Password: {entry[title]['password']}")
            return
    print("Not found.")

def remove_password(data):
    """Remove a password entry from the vault."""
    title = input("Title to remove: ")
    for i, entry in enumerate(data["passvault"]):
        if title in entry:
            data["passvault"].pop(i)
            print("Removed.")
            return
    print("Not found.")

def main():
    """Main function for the password manager."""
    global MASTER_PASSWORD
    print("Password Manager")
    if not os.path.exists(FILENAME):
        MASTER_PASSWORD = getpass.getpass("Create master password: ")
    data = load_data()

    while True:
        print("\n1. Add password\n2. List\n3. View\n4. Remove\n5. Save & Exit")
        choice = input("> ")
        if choice == '1': 
            add_password(data)
        elif choice == '2': 
            list_entries(data)
        elif choice == '3': 
            display_password(data)
        elif choice == '4': 
            remove_password(data)
        elif choice == '5':
            save_data(data)
            print("Saved. Goodbye.")
            break

if __name__ == "__main__":
    main()
