"""
shopping_cart.py

A simple ShoppingCart implementation for managing items, quantities, and total price.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Tuple


@dataclass
class CartItem:
    """Represents a single item in the shopping cart."""
    name: str
    price: float
    quantity: int = 1

    def __post_init__(self) -> None:
        if self.price < 0:
            raise ValueError("Price cannot be negative.")
        if self.quantity <= 0:
            raise ValueError("Quantity must be a positive integer.")

    @property
    def total(self) -> float:
        """Return total price for this item (price * quantity)."""
        return self.price * self.quantity


class ShoppingCart:
    """
    ShoppingCart provides basic cart operations:
    - add_item(name, price, quantity=1)
    - remove_item(name, quantity=None)
    - get_total()
    - list_items()
    - clear()
    """

    def __init__(self) -> None:
        # Store items keyed by product name for quick lookup.
        self._items: Dict[str, CartItem] = {}

    def add_item(self, name: str, price: float, quantity: int = 1) -> None:
        """
        Add an item to the cart or increase its quantity if it already exists.

        Args:
            name: Unique identifier for the product.
            price: Unit price of the product (must be non‑negative).
            quantity: Number of units to add (must be positive).

        Raises:
            ValueError: If price is negative or quantity is not positive.
        """
        if price < 0:
            raise ValueError("Price cannot be negative.")
        if quantity <= 0:
            raise ValueError("Quantity must be a positive integer.")

        if name in self._items:
            existing = self._items[name]
            existing.quantity += quantity
        else:
            self._items[name] = CartItem(name=name, price=price, quantity=quantity)

    def remove_item(self, name: str, quantity: int | None = None) -> None:
        """
        Remove an item completely or decrease its quantity.

        Args:
            name: Name of the product to remove.
            quantity: If provided, decrease the quantity by this amount.
                      If the resulting quantity is <= 0, the item is removed.
                      If None, the item is removed entirely.

        Raises:
            KeyError: If the item does not exist in the cart.
            ValueError: If quantity is provided and is not positive.
        """
        if name not in self._items:
            raise KeyError(f"Item '{name}' not found in the cart.")

        if quantity is None:
            del self._items[name]
            return

        if quantity <= 0:
            raise ValueError("Quantity to remove must be a positive integer.")

        current = self._items[name]
        if quantity >= current.quantity:
            del self._items[name]
        else:
            current.quantity -= quantity

    def get_total(self) -> float:
        """Calculate and return the total price of all items in the cart."""
        return sum(item.total for item in self._items.values())

    def list_items(self) -> List[Tuple[str, float, int]]:
        """
        Return a list of items in the cart.

        Each entry is a tuple: (name, price, quantity).
        """
        return [(item.name, item.price, item.quantity) for item in self._items.values()]

    def clear(self) -> None:
        """Remove all items from the cart."""
        self._items.clear()

    def __len__(self) -> int:
        """Number of distinct product types in the cart."""
        return len(self._items)

    def __repr__(self) -> str:
        items_repr = ", ".join(
            f"{item.name} (price={item.price}, qty={item.quantity})"
            for item in self._items.values()
        )
        return f"<ShoppingCart items=[{items_repr}] total={self.get_total():.2f}>"

    # Convenience methods for iteration
    def __iter__(self):
        """Iterate over CartItem objects."""
        return iter(self._items.values())