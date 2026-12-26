class ShoppingCart:
    """A simple shopping cart that allows adding, removing, and viewing items."""

    def __init__(self):
        self.items = []

    def add_to_cart(self, product_name, quantity=1, price=0.0):
        """Add a product to the cart.

        Args:
            product_name: Name of the product to add.
            quantity: Number of units to add (default 1).
            price: Price per unit (default 0.0).
        """
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")
        if price < 0:
            raise ValueError("Price cannot be negative.")

        product = {
            "name": product_name,
            "quantity": quantity,
            "price": price,
        }

        # If the product already exists, increase its quantity
        for item in self.items:
            if item["name"] == product_name:
                item["quantity"] += quantity
                item["price"] = price
                print(f"Updated '{product_name}' quantity to {item['quantity']}.")
                return

        self.items.append(product)
        print(f"Added '{product_name}' (qty: {quantity}, price: {price:.2f}) to cart.")

    def remove_from_cart(self, product_name):
        """Remove a product from the cart by name.

        Args:
            product_name: Name of the product to remove.
        """
        for i, item in enumerate(self.items):
            if item["name"] == product_name:
                removed = self.items.pop(i)
                print(f"Removed '{removed['name']}' from cart.")
                return
        print(f"'{product_name}' not found in cart.")

    def view_cart(self):
        """Display all items currently in the cart."""
        if not self.items:
            print("Cart is empty.")
            return
        print("\n--- Shopping Cart ---")
        for item in self.items:
            subtotal = item["quantity"] * item["price"]
            print(f"  {item['name']}: {item['quantity']} x {item['price']:.2f} = {subtotal:.2f}")
        print(f"  Total: {self.get_total():.2f}")
        print("---------------------\n")

    def get_total(self):
        """Calculate and return the total price of all items in the cart."""
        return sum(item["quantity"] * item["price"] for item in self.items)

    def get_item_count(self):
        """Return the total number of individual items in the cart."""
        return sum(item["quantity"] for item in self.items)

    def clear_cart(self):
        """Remove all items from the cart."""
        self.items.clear()
        print("Cart has been cleared.")


if __name__ == "__main__":
    cart = ShoppingCart()

    cart.add_to_cart("Laptop", quantity=1, price=999.99)
    cart.add_to_cart("Mouse", quantity=2, price=29.99)
    cart.add_to_cart("Keyboard", quantity=1, price=79.99)
    cart.add_to_cart("Mouse", quantity=1, price=29.99)

    cart.view_cart()

    cart.remove_from_cart("Keyboard")
    cart.view_cart()

    print(f"Total items: {cart.get_item_count()}")
    print(f"Total price: {cart.get_total():.2f}")

    cart.clear_cart()
    cart.view_cart()