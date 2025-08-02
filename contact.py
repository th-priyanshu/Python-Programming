import json
import os

CONTACTS_FILE = 'contacts.json'


def load_contacts():
    if not os.path.exists(CONTACTS_FILE):
        return []
    with open(CONTACTS_FILE, 'r') as f:
        return json.load(f)


def save_contacts(contacts):
    with open(CONTACTS_FILE, 'w') as f:
        json.dump(contacts, f, indent=4)


def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")
    address = input("Enter address: ")

    contacts = load_contacts()
    contacts.append({
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    })
    save_contacts(contacts)
    print("Contact added successfully!")


def view_contacts():
    contacts = load_contacts()
    if not contacts:
        print("No contacts found.")
    else:
        print("\nContact List:")
        for idx, contact in enumerate(contacts, 1):
            print(f"{idx}. {contact['name']} | {contact['phone']}")


def search_contact():
    search_term = input("Enter name or phone number to search: ").lower()
    contacts = load_contacts()
    found = False
    for contact in contacts:
        if search_term in contact['name'].lower() or search_term in contact['phone']:
            print("\nContact Found:")
            print(f"Name: {contact['name']}")
            print(f"Phone: {contact['phone']}")
            print(f"Email: {contact['email']}")
            print(f"Address: {contact['address']}")
            found = True
    if not found:
        print("No matching contact found.")


def update_contact():
    phone = input("Enter phone number of the contact to update: ")
    contacts = load_contacts()
    for contact in contacts:
        if contact['phone'] == phone:
            print("Leave blank to keep current value.")
            name = input(f"New name ({contact['name']}): ") or contact['name']
            new_phone = input(f"New phone ({contact['phone']}): ") or contact['phone']
            email = input(f"New email ({contact['email']}): ") or contact['email']
            address = input(f"New address ({contact['address']}): ") or contact['address']

            contact.update({"name": name, "phone": new_phone, "email": email, "address": address})
            save_contacts(contacts)
            print("Contact updated successfully.")
            return
    print("Contact not found.")


def delete_contact():
    phone = input("Enter phone number of the contact to delete: ")
    contacts = load_contacts()
    updated_contacts = [contact for contact in contacts if contact['phone'] != phone]
    if len(updated_contacts) == len(contacts):
        print("Contact not found.")
    else:
        save_contacts(updated_contacts)
        print("Contact deleted successfully.")


def menu():
    while True:
        print("\n==== Contact Manager ====")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Choose an option (1-6): ")

        if choice == '1':
            add_contact()
        elif choice == '2':
            view_contacts()
        elif choice == '3':
            search_contact()
        elif choice == '4':
            update_contact()
        elif choice == '5':
            delete_contact()
        elif choice == '6':
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    menu()
