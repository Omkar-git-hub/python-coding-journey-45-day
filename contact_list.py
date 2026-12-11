class Contact:
    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email

    def __str__(self):
        return f"Name: {self.name}, Phone: {self.phone}, Email: {self.email}"


class ContactList:
    def __init__(self):
        self.contacts = []

    def add_contact(self, contact):
        self.contacts.append(contact)

    def remove_contact(self, name):
        self.contacts = [c for c in self.contacts if c.name != name]

    def find_contact(self, name):
        for contact in self.contacts:
            if contact.name == name:
                return contact
        return None

    def display_contacts(self):
        if not self.contacts:
            print("No contacts found.")
        else:
            for contact in self.contacts:
                print(contact)


def main():
    contact_list = ContactList()

    contact1 = Contact("Alice", "123-456-7890", "alice@example.com")
    contact2 = Contact("Bob", "987-654-3210", "bob@example.com")
    contact3 = Contact("Charlie", "555-123-4567", "charlie@example.com")

    contact_list.add_contact(contact1)
    contact_list.add_contact(contact2)
    contact_list.add_contact(contact3)

    print("All Contacts:")
    contact_list.display_contacts()

    print("\nFinding Bob:")
    found = contact_list.find_contact("Bob")
    if found:
        print(found)
    else:
        print("Contact not found.")

    contact_list.remove_contact("Charlie")
    print("\nAfter removing Charlie:")
    contact_list.display_contacts()


if __name__ == "__main__":
    main()