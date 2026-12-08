def sort_names_alphabetically(names):
    """
    Return a new list containing the names sorted alphabetically.

    The sorting is case‑insensitive, preserving the original case of each
    name in the returned list.

    Parameters
    ----------
    names : list of str
        The list of names to sort.

    Returns
    -------
    list of str
        A new list with the names sorted alphabetically.
    """
    if not isinstance(names, list):
        raise TypeError("names must be a list")
    # Ensure all elements are strings
    for name in names:
        if not isinstance(name, str):
            raise TypeError("all items in names must be strings")
    return sorted(names, key=lambda n: n.lower())


if __name__ == "__main__":
    sample_names = ["Alice", "bob", "Charlie", "bob", "dave"]
    print(sort_names_alphabetically(sample_names))