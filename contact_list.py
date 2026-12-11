"""
Simple contact list management module.
"""

# List to store contacts. Each contact is represented as a dictionary
# with keys: 'name', 'phone', 'email'.
contacts = []

def add_contact(name: str, phone: str, email: str) -> dict:
    """
    Add a new contact to the contacts list.

    Parameters:
        name (str): The contact's name.
        phone (str): The contact's phone number.
        email (str): The contact's email address.

    Returns:
        dict: The contact dictionary that was added.
    """
    contact = {"name": name, "phone": phone, "email": email}
    contacts.append(contact)
    return contact

def get_all_contacts() -> list:
    """
    Return a copy of the contacts list.
    """
    return contacts.copy()