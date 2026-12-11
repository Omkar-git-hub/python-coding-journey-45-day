class Contact:
    """
    Represents a single contact with a name, phone number, and email address.
    """
    def __init__(self, name: str, phone: str, email: str):
        self.name = name
        self.phone = phone
        self.email = email

    def __repr__(self) -> str:
        return f"Contact(name={self.name!r}, phone={self.phone!r}, email={self.email!r})"

    def __eq__(self, other):
        if not isinstance(other, Contact):
            return NotImplemented
        return (
            self.name == other.name
            and self.phone == other.phone
            and self.email == other.email
        )


class ContactList:
    """
    A simple in-memory contact list that supports adding, finding, and deleting contacts.
    """
    def __init__(self):
        self._contacts: list[Contact] = []

    def add_contact(self, name: str, phone: str, email: str) -> Contact:
        """
        Adds a new contact to the list.

        Parameters
        ----------
        name : str
            The contact's name.
        phone : str
            The contact's phone number.
        email : str
            The contact's email address.

        Returns
        -------
        Contact
            The newly created contact instance.
        """
        contact = Contact(name, phone, email)
        self._contacts.append(contact)
        return contact

    def find_contact(self, name: str) -> Contact | None:
        """
        Searches for a contact by name.

        Parameters
        ----------
        name : str
            The name to search for.

        Returns
        -------
        Contact | None
            The matching contact or None if not found.
        """
        for contact in self._contacts:
            if contact.name == name:
                return contact
        return None

    def delete_contact(self, name: str) -> Contact:
        """
        Deletes a contact by name.

        Parameters
        ----------
        name : str
            The name of the contact to delete.

        Returns
        -------
        Contact
            The deleted contact instance.

        Raises
        ------
        ValueError
            If no contact with the given name exists.
        """
        contact = self.find_contact(name)
        if contact is None:
            raise ValueError(f"Contact with name '{name}' not found.")
        self._contacts.remove(contact)
        return contact

    def list_contacts(self) -> list[Contact]:
        """
        Returns a shallow copy of the contact list.

        Returns
        -------
        list[Contact]
            A list of all contacts.
        """
        return list(self._contacts)

    def __len__(self) -> int:
        return len(self._contacts)

    def __iter__(self):
        return iter(self._contacts)