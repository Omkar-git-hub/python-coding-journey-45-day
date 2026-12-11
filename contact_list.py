def add_contact(contacts, name, phone, email):
    """Add a new contact to the list."""
    contact = {"name": name, "phone": phone, "email": email}
    contacts.append(contact)
    return contacts


def display_contacts(contacts):
    """Display all contacts."""
    if not contacts:
        print("No contacts found.")
        return
    for i, contact in enumerate(contacts, 1):
        print(f"{i}. Name: {contact['name']}, Phone: {contact['phone']}, Email: {contact['email']}")


def find_contact(contacts, name):
    """Find a contact by name."""
    for i, contact in enumerate(contacts):
        if contact["name"].lower() == name.lower():
            return i
    return -1


def update_contact(contacts, index, name=None, phone=None, email=None):
    """Update an existing contact at the given index."""
    if index < 0 or index >= len(contacts):
        print("Invalid contact index.")
        return contacts
    if name is not None:
        contacts[index]["name"] = name
    if phone is not None:
        contacts[index]["phone"] = phone
    if email is not None:
        contacts[index]["email"] = email
    return contacts


def delete_contact(contacts, index):
    """Delete a contact at the given index."""
    if index < 0 or index >= len(contacts):
        print("Invalid contact index.")
        return contacts
    contacts.pop(index)
    return contacts


def main():
    contacts = []
    while True:
        print("\n--- Contact List ---")
        print("1. Add Contact")
        print("2. Display Contacts")
        print("3. Find Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter name: ")
            phone = input("Enter phone: ")
            email = input("Enter email: ")
            add_contact(contacts, name, phone, email)
            print("Contact added successfully.")
        elif choice == "2":
            display_contacts(contacts)
        elif choice == "3":
            name = input("Enter name to search: ")
            index = find_contact(contacts, name)
            if index != -1:
                print(f"Contact found at index {index}: {contacts[index]}")
            else:
                print("Contact not found.")
        elif choice == "4":
            display_contacts(contacts)
            index = int(input("Enter contact index to update: "))
            name = input("Enter new name (press Enter to keep current): ")
            phone = input("Enter new phone (press Enter to keep current): ")
            email = input("Enter new email (press Enter to keep current): ")
            update_contact(
                contacts,
                index,
                name if name else None,
                phone if phone else None,
                email if email else None,
            )
            print("Contact updated successfully.")
        elif choice == "5":
            display_contacts(contacts)
            index = int(input("Enter contact index to delete: "))
            delete_contact(contacts, index)
            print("Contact deleted successfully.")
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()