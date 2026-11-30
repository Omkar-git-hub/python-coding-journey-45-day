"""
search_objects_by_attribute

This module provides a utility function to search a list of objects for those that
have a specific attribute value.

The function is intentionally simple and does not perform any type checking
beyond what is required to safely access attributes. It returns a list of
objects that match the given attribute name and value.

Example usage:

    class Person:
        def __init__(self, name, age):
            self.name = name
            self.age = age

    people = [Person("Alice", 30), Person("Bob", 25), Person("Charlie", 30)]
    result = search_objects_by_attribute(people, "age", 30)
    # result will contain the Person objects for Alice and Charlie
"""

def search_objects_by_attribute(objects, attribute_name, attribute_value):
    """
    Search a list of objects for those that have an attribute with a specific value.

    Parameters
    ----------
    objects : Iterable
        An iterable of objects to search.
    attribute_name : str
        The name of the attribute to look for on each object.
    attribute_value : Any
        The value that the attribute must equal for the object to be included
        in the result.

    Returns
    -------
    list
        A list of objects from ``objects`` that have an attribute named
        ``attribute_name`` whose value is equal to ``attribute_value``.
        Objects that do not have the attribute are ignored.

    Notes
    -----
    - The function uses ``hasattr`` and ``getattr`` to safely access attributes.
    - The comparison is performed using the ``==`` operator.
    - The function preserves the order of the original iterable.
    """
    matched = []
    for obj in objects:
        if hasattr(obj, attribute_name):
            try:
                if getattr(obj, attribute_name) == attribute_value:
                    matched.append(obj)
            except Exception:
                # If accessing the attribute raises an exception, skip the object.
                continue
    return matched