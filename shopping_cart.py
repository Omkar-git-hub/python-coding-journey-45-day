"""
shopping_cart.py

Utility functions for handling a simple shopping cart.

The cart is represented as an iterable of items where each item is a
dictionary containing at least the keys:
    - "price": numeric value representing the unit price of the item.
    - "quantity": integer (or numeric) representing how many units of the
      item are in the cart.

The primary function provided by this module is ``calculate_cart_total`` which
returns the total cost of all items in the cart.

Example
-------
>>> cart = [
...     {"name": "Apple", "price": 0.5, "quantity": 4},
...     {"name": "Bread", "price": 2.0, "quantity": 1},
... ]
>>> calculate_cart_total(cart)
4.0
"""

from __future__ import annotations

from collections.abc import Iterable
from numbers import Number
from typing import Dict, List, Mapping, Union


def _validate_item(item: Mapping[str, Union[Number, int]]) -> None:
    """
    Validate a single cart item.

    The function ensures that the required keys ``price`` and ``quantity`` are
    present and that their values are numeric.  It raises ``ValueError`` with a
    clear message if validation fails.

    Parameters
    ----------
    item: Mapping[str, Union[Number, int]]
        The cart item to validate.

    Raises
    ------
    ValueError
        If ``price`` or ``quantity`` is missing or not numeric.
    """
    if "price" not in item:
        raise ValueError("Cart item missing required key: 'price'")
    if "quantity" not in item:
        raise ValueError("Cart item missing required key: 'quantity'")

    price = item["price"]
    quantity = item["quantity"]

    if not isinstance(price, Number):
        raise ValueError(f"Item price must be numeric, got {type(price).__name__}")
    if not isinstance(quantity, (int, float)):
        raise ValueError(
            f"Item quantity must be numeric (int or float), got {type(quantity).__name__}"
        )
    if quantity < 0:
        raise ValueError("Item quantity cannot be negative")
    if price < 0:
        raise ValueError("Item price cannot be negative")


def calculate_cart_total(cart: Iterable[Mapping[str, Union[Number, int]]]) -> float:
    """
    Calculate the total cost of all items in a shopping cart.

    The function iterates over the provided ``cart`` iterable, validates each
    item, and accumulates the product of ``price`` and ``quantity`` for each
    item.  The result is returned as a ``float`` to preserve any fractional
    cents.

    Parameters
    ----------
    cart: Iterable[Mapping[str, Union[Number, int]]]
        An iterable (e.g., list, tuple, generator) of cart items.

    Returns
    -------
    float
        The total cost of the cart.

    Raises
    ------
    ValueError
        If any item in the cart is missing required keys or contains invalid
        values.
    TypeError
        If ``cart`` is not iterable.
    """
    if not isinstance(cart, Iterable):
        raise TypeError("cart must be an iterable of item mappings")

    total: float = 0.0
    for idx, item in enumerate(cart):
        if not isinstance(item, Mapping):
            raise ValueError(
                f"Cart item at index {idx} is not a mapping/dictionary: {item!r}"
            )
        _validate_item(item)
        total += float(item["price"]) * float(item["quantity"])

    # Round to two decimal places to avoid floating‑point representation issues
    return round(total, 2)


__all__: List[str] = ["calculate_cart_total"]