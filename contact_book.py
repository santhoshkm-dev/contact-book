"""
Contact Book - a simple command line app.

Built only with Python basics:
functions, dictionaries, loops, string methods,
file handling (JSON), and error handling (try/except).
"""

import json
import os

FILE_NAME = "contacts.json"
BACKUP_NAME = "contacts_damaged_backup.json"


# ---------------------------------------------------------------
# File handling: save and load contacts
# ---------------------------------------------------------------
def load_contacts():
    """Read contacts from the JSON file.
    Return an empty dictionary if the file does not exist yet."""
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        # The file is damaged. Keep a backup so no data is lost.
        os.replace(FILE_NAME, BACKUP_NAME)
        print(f"Warning: {FILE_NAME} was damaged. A backup was saved as {BACKUP_NAME}.")
        return {}


def save_contacts(contacts):
    """Write all contacts to the JSON file."""
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(contacts, file, indent=4, ensure_ascii=False)


# ---------------------------------------------------------------
# Small helper functions (reused in many places)
# ---------------------------------------------------------------
def print_line(char="-"):
    print(char * 55)


def read_name(prompt):
    """Ask for a name and remove extra spaces: '  Raj   Kumar ' -> 'Raj Kumar'."""
    return " ".join(input(prompt).split())


def find_name(contacts, name):
    """Find a name ignoring capital letters. Return the saved name or None."""
    for saved_name in contacts:
        if saved_name.lower() == name.lower():
            return saved_name
    return None


def clean_phone(number):
    """Return a valid 10 digit phone number as text, or None if invalid.
    Spaces, dashes and a +91 at the start are allowed in the input."""
    phone = number.replace(" ", "").replace("-", "")
    if phone.startswith("+91"):
        phone = phone[3:]
    if phone.isdigit() and len(phone) == 10:
        return phone
    return None


def is_valid_email(email):
    """Simple email check: one '@', text before it, and a dot in the domain."""
    if email.count("@") != 1 or " " in email:
        return False
    local, domain = email.split("@")
    if local == "" or "." not in domain:
        return False
    return not domain.startswith(".") and not domain.endswith(".")


def ask_yes_no(question):
    """Keep asking until the user types y or n."""
    while True:
        answer = input(question + " (y/n): ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please type y or n.")


def show_contact(name, details):
    """Print one contact."""
    email = details.get("email", "") or "-"
    print(f"Name : {name}")
    print(f"Phone: {details['phone']}")
    print(f"Email: {email}")


# ---------------------------------------------------------------
# Menu
# ---------------------------------------------------------------
def show_menu():
    print()
    print_line()
    print("--- Contact Book Menu ---")
    print("1. Add contact")
    print("2. View all contacts")
    print("3. Search contact")
    print("4. Edit contact")
    print("5. Delete contact")
    print("6. Exit")


# ---------------------------------------------------------------
# Main features
# ---------------------------------------------------------------
def add_contact(contacts):
    print_line("*")
    name = read_name("Enter contact's name: ")
    if name == "":
        print("Name cannot be empty!")
        return

    if find_name(contacts, name):
        print(f"{name} already exists. Use 'Edit contact' to change it.")
        return

    phone = clean_phone(input("Enter phone number (10 digits): "))
    if phone is None:
        print("Invalid phone! Please enter 10 digits. Example: 9876543210")
        return

    email = input("Enter email (optional): ").strip().lower()
    if email != "" and not is_valid_email(email):
        print("Invalid email! Example: name@gmail.com")
        return

    contacts[name] = {"phone": phone, "email": email}
    save_contacts(contacts)
    print(f"Contact {name} has been added successfully!")


def view_contacts(contacts):
    if not contacts:
        print("Your contact book is empty!")
        return

    print_line("*")
    print(f"--- Contact List ({len(contacts)} total) ---")
    print(f"{'No.':<5}{'Name':<22}{'Phone':<14}Email")
    print_line()
    # sorted() with key=str.lower gives A-Z order, ignoring capital letters
    for number, name in enumerate(sorted(contacts, key=str.lower), start=1):
        details = contacts[name]
        email = details.get("email", "") or "-"
        print(f"{number:<5}{name:<22}{details['phone']:<14}{email}")


def search_contact(contacts):
    print_line("*")
    query = input("Search by name or phone: ").strip()
    if query == "":
        print("Please type something to search.")
        return

    search = query.lower()
    matches = []
    for name, details in contacts.items():
        if search in name.lower() or search in details["phone"]:
            matches.append(name)

    if not matches:
        print(f"No contact found for '{query}'.")
        return

    print(f"Found {len(matches)} contact(s):")
    for name in sorted(matches, key=str.lower):
        print_line()
        show_contact(name, contacts[name])


def edit_contact(contacts):
    print_line("*")
    name = find_name(contacts, read_name("Enter the name of the contact to edit: "))
    if name is None:
        print("Contact not found in your contact book.")
        return

    old_phone = contacts[name]["phone"]
    old_email = contacts[name].get("email", "")
    print(f"Editing {name}. Press Enter to keep the old value.")
    new_phone = input(f"New phone [{old_phone}]: ").strip()
    new_email = input(f"New email [{old_email or '-'}]: ").strip().lower()

    phone = old_phone
    email = old_email

    # Check everything first, save only if all values are valid
    if new_phone != "":
        cleaned = clean_phone(new_phone)
        if cleaned is None:
            print("Invalid phone! Nothing was changed.")
            return
        phone = cleaned

    if new_email != "":
        if not is_valid_email(new_email):
            print("Invalid email! Nothing was changed.")
            return
        email = new_email

    contacts[name] = {"phone": phone, "email": email}
    save_contacts(contacts)
    print(f"Contact {name} has been updated successfully!")


def delete_contact(contacts):
    print_line("*")
    name = find_name(contacts, read_name("Enter the name of the contact to delete: "))
    if name is None:
        print("Contact not found in your contact book.")
        return

    if ask_yes_no(f"Are you sure you want to delete {name}?"):
        del contacts[name]
        save_contacts(contacts)
        print(f"Contact {name} has been deleted successfully!")
    else:
        print("Delete cancelled.")


# ---------------------------------------------------------------
# Main program
# ---------------------------------------------------------------
def main():
    contacts = load_contacts()
    print(f"Welcome to Contact Book! {len(contacts)} contact(s) loaded.")

    while True:
        try:
            show_menu()
            choice = input("Enter your choice (1 to 6): ").strip()

            if choice == "1":
                add_contact(contacts)
            elif choice == "2":
                view_contacts(contacts)
            elif choice == "3":
                search_contact(contacts)
            elif choice == "4":
                edit_contact(contacts)
            elif choice == "5":
                delete_contact(contacts)
            elif choice == "6":
                print("Goodbye!")
                break
            else:
                print("Invalid choice! Please enter a number from 1 to 6.")
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()
