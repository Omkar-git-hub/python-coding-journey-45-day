def convert_to_uppercase(names):
    """
    Convert a list of names to uppercase.

    Parameters
    ----------
    names : list of str
        List containing names to be converted.

    Returns
    -------
    list of str
        List of names converted to uppercase.

    Raises
    ------
    TypeError
        If the input is not a list or contains non-string elements.
    """
    if not isinstance(names, list):
        raise TypeError("Input must be a list of strings")

    # Ensure all elements are strings
    for name in names:
        if not isinstance(name, str):
            raise TypeError("All elements in the list must be strings")

    return [name.upper() for name in names]