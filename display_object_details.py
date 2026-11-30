"""
Utility to display details of an object.

The `display_object_details` function returns a formatted string containing the
class name of the given object and a representation of its attributes.
If the object does not have a `__dict__` (e.g., built‑in types), the function
falls back to using `repr` of the object.

Example
-------
>>> class Person:
...     def __init__(self, name, age):
...         self.name = name
...         self.age = age
...
>>> p = Person("Alice", 30)
>>> display_object_details(p)
'Person(name=Alice, age=30)'

The implementation avoids raising exceptions for objects without a
`__dict__` and ensures a deterministic ordering of attributes for
reproducible output.
"""

from typing import Any


def _format_attribute_value(value: Any) -> str:
    """
    Convert an attribute value to a string suitable for display.

    - Strings are shown without surrounding quotes.
    - Other types use their `repr` representation.
    """
    if isinstance(value, str):
        return value
    return repr(value)


def display_object_details(obj: Any) -> str:
    """
    Return a human‑readable string describing the object's class and its attributes.

    Parameters
    ----------
    obj: Any
        The object whose details are to be displayed.

    Returns
    -------
    str
        Formatted string in the form:
        ``ClassName(attr1=value1, attr2=value2, ...)``

    If the object does not expose a ``__dict__`` (e.g., built‑in types or
    objects using ``__slots__`` without a ``__dict__``), the function returns
    ``ClassName(repr)`` where *repr* is the result of ``repr(obj)``.
    """
    class_name = obj.__class__.__name__

    # Try to obtain a dictionary of attributes.
    attr_dict = getattr(obj, "__dict__", None)

    if isinstance(attr_dict, dict) and attr_dict:
        # Sort attributes for deterministic output.
        sorted_items = sorted(attr_dict.items())
        formatted_parts = [
            f"{key}={_format_attribute_value(value)}" for key, value in sorted_items
        ]
        attrs_str = ", ".join(formatted_parts)
        return f"{class_name}({attrs_str})"
    else:
        # Fallback for objects without __dict__ or with empty dict.
        return f"{class_name}({repr(obj)})"