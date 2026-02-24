from __future__ import annotations

import getpass
from datetime import datetime

from .generator import generate_secure_password
from .paths import (
    LOG_FILE_PATH,
    MASTER_LOGIN_PATH,
    PASSWORD_FILE_PATH,
    ensure_data_dir,
)
from .storage import read_json, write_json

# Dummy data (created only if files don't exist)
DUMMY_MASTER_LOGIN = {
    "Jimmy": "robert@123",
    "Angela": "2009_Bonnet",
}

DUMMY_APP_PASSWORD = {
    "Jimmy": [
        {"domain": "Facebook", "pwd": "JimmyGordan"},
        {"domain": "Instagram", "pwd": "B0atm@n"},
    ],
    "Angela": [
        {"domain": "Facebook", "pwd": "NelsonM009"},
        {"domain": "Instagram", "pwd": "Mikcy&Angela"},
    ],
}

def log_update(message: str) -> None:
    ensure_data_dir()
    with LOG_FILE_PATH.open("a", encoding="utf-8") as f:
        f.write(f"{datetime.now().isoformat(timespec='seconds')} - {message}\n")

def init_files() -> None:
    ensure_data_dir()
    if not MASTER_LOGIN_PATH.exists():
        write_json(MASTER_LOGIN_PATH, DUMMY_MASTER_LOGIN)
    if not PASSWORD_FILE_PATH.exists():
        write_json(PASSWORD_FILE_PATH, DUMMY_APP_PASSWORD)

def read_master_login() -> dict[str, str]:
    return read_json(MASTER_LOGIN_PATH, {})

def read_passwords() -> dict[str, list[dict[str, str]]]:
    return read_json(PASSWORD_FILE_PATH, {})

def write_passwords(data: dict[str, list[dict[str, str]]]) -> None:
    write_json(PASSWORD_FILE_PATH, data)

def add_password(uid: str) -> None:
    app_password = read_passwords()

    print("=" * 40)
    print(f"{'Add Password'.center(40)}")
    print("=" * 40)

    domain = input("Enter the domain name: ").strip()
    print("<====== If you want a random password, leave it blank. ======>")
    password = input("Enter the password for the domain: ").strip()

    if password == "":
        password = generate_secure_password()

    if uid not in app_password:
        app_password[uid] = []

    new_entry = {"domain": domain, "pwd": password}
    app_password[uid].append(new_entry)

    write_passwords(app_password)
    log_update(f"Added password for {domain} under user {uid}")

    print("*" * 40)
    print(f"Password for {domain} has been added successfully.")
    print("*" * 40)

def retrieve_password(uid: str) -> None:
    app_password = read_passwords()

    if uid in app_password and app_password[uid]:
        print("=" * 40)
        print(f"{'Stored Passwords'.center(40)}")
        print("=" * 40)

        for index, entry in enumerate(app_password[uid], 1):
            print(f"{index}. {entry['domain']}")

        try:
            choice = int(input("\nEnter the option number to display the password: "))
            if 0 < choice <= len(app_password[uid]):
                selected_entry = app_password[uid][choice - 1]
                print("*" * 40)
                print(f"Password for {selected_entry['domain']} ==> {selected_entry['pwd']}")
                print("*" * 40)
                log_update(f"Retrieved password for {selected_entry['domain']} under user {uid}")
            else:
                print("\n[!] Invalid option selected. Please choose a valid number.\n")
        except ValueError:
            print("\n[!] Please enter a valid number.\n")
    else:
        print("\n[!] No passwords stored or user not found.\n")

def update_password(uid: str) -> None:
    app_password = read_passwords()

    if uid in app_password and app_password[uid]:
        print("=" * 40)
        print(f"{'Stored Passwords'.center(40)}")
        print("=" * 40)

        for index, entry in enumerate(app_password[uid], 1):
            print(f"{index}. {entry['domain']}")

        try:
            choice = int(input("\nEnter the option number to update the password: "))
            if 0 < choice <= len(app_password[uid]):
                selected_entry = app_password[uid][choice - 1]

                print("<====== If you want a random password, leave it blank. ======>")
                new_password = input(f"Enter the new password for {selected_entry['domain']}: ").strip()

                if new_password == "":
                    selected_entry["pwd"] = generate_secure_password()
                else:
                    selected_entry["pwd"] = new_password

                write_passwords(app_password)
                log_update(f"Updated password for {selected_entry['domain']} under user {uid}")

                print("*" * 40)
                print(f"Password for {selected_entry['domain']} updated successfully.")
                print("*" * 40)
            else:
                print("\n[!] Invalid option selected. Please choose a valid number.\n")
        except ValueError:
            print("\n[!] Please enter a valid number.\n")
    else:
        print("\n[!] No passwords stored or user not found.\n")

def delete_password(uid: str) -> None:
    app_password = read_passwords()

    if uid in app_password and app_password[uid]:
        print("=" * 40)
        print(f"{'Stored Passwords'.center(40)}")
        print("=" * 40)

        for index, entry in enumerate(app_password[uid], 1):
            print(f"{index}. {entry['domain']}")

        try:
            choice = int(input("\nEnter the option number to delete the password: "))
            if 0 < choice <= len(app_password[uid]):
                deleted_entry = app_password[uid].pop(choice - 1)

                write_passwords(app_password)

                # NOTE: In real systems, do NOT log passwords.
                log_update(f"Deleted password for {deleted_entry['domain']} under user {uid}")

                print("*" * 40)
                print(f"Password for {deleted_entry['domain']} deleted successfully.")
                print("*" * 40)
            else:
                print("\n[!] Invalid option selected. Please choose a valid number.\n")
        except ValueError:
            print("\n[!] Please enter a valid number.\n")
    else:
        print("\n[!] No passwords stored or user not found.\n")

def main() -> int:
    init_files()

    master_login = read_master_login()

    while True:
        print("=" * 40)
        print(f"{'Welcome to the Password Manager'.center(40)}")
        print("=" * 40)

        uid = input("Enter your UID: ").strip()
        if uid not in master_login:
            print("\n[!] User not found.\n")
            continue

        pss = getpass.getpass("Enter your password: ").strip()
        if master_login[uid] != pss:
            print("\n[!] Password mismatch.\n")
            continue
        log_update(f"User {uid} logged in")
        print("*" * 40)
        print(f"{f'Login successful - Welcome {uid}'.center(40)}")
        print("*" * 40)

        while True:
            print("\nSelect an option:")
            print("+" * 40)
            print("1. Add Password")
            print("2. Retrieve Password")
            print("3. Update Password")
            print("4. Delete Password")
            print("9. Exit")
            print("+" * 40)

            choice = input("Choose an option: ").strip()

            if choice == "1":
                add_password(uid)
            elif choice == "2":
                retrieve_password(uid)
            elif choice == "3":
                update_password(uid)
            elif choice == "4":
                delete_password(uid)
            elif choice == "9":
                print(f"\n[!] Exiting the Password Manager. Stay safe! - {uid}")
                break
            else:
                print("\n[!] Invalid option. Please try again.\n")

        print("=" * 40)
        print(f"{'Thank you for using the Password Manager!'.center(40)}")
        print("=" * 40)
        return 0