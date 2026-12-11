"""
Contact List Module
-------------------

This module provides a simple in‑memory contact list and utilities to work with it.
It originally contained only a static list of contacts.  The new functionality
adds a helper to search for contacts by name.

The search is case‑insensitive and returns a list of matching contact dictionaries.
If no contacts match, an empty list is returned.

Typical usage::

    from contact_list import CONTACTS, search_contact

    matches = search_contact("alice")
    if matches:
        for contact in matches:
            print(contact)
    else:
        print("No contact found.")
"""

# ---------------------------------------------------------------------------
# Sample contact data
# ---------------------------------------------------------------------------
# The repository already contains a list of contacts used by other exercises.
# If the list does not exist, we initialise it with a few example entries.
# ---------------------------------------------------------------------------

try:
    CONTACTS  # type: ignore[name-defined]
except NameError:
    CONTACTS = [
        {"name": "Alice Johnson", "phone": "555-0101", "email": "alice@example.com"},
        {"name": "Bob Smith", "phone": "555-0202", "email": "bob@example.com"},
        {"name": "Charlie Brown", "phone": "555-0303", "email": "charlie@example.com"},
    ]

def search_contact(name: str):
    """
    Search the global ``CONTACTS`` list for contacts whose ``name`` field matches
    the supplied ``name`` argument.

    The comparison is case‑insensitive and looks for *exact* name matches.
    If you need partial matching, you can adapt the implementation accordingly.

    Parameters
    ----------
    name: str
        The name to search for.

    Returns
    -------
    list[dict]
        A list of contact dictionaries that match the search criteria.
        The list is empty when no contact matches.
    """
    if not isinstance(name, str):
        raise TypeError("name must be a string")

    # Normalise the search term for case‑insensitive comparison
    target = name.strip().lower()

    # Return all contacts whose name matches exactly (case‑insensitive)
    matches = [
        contact for contact in CONTACTS
        if isinstance(contact, dict) and contact.get("name", "").strip().lower() == target
    ]

    return matches

# Exported symbols for ``from contact_list import *``
__all__ = ["CONTACTS", "search_contact"]