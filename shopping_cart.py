class ShoppingCart:
    """
    A simple shopping cart implementation that allows adding, removing, and
    calculating the total price of products. Each product is expected to be a
    dictionary containing at least a 'name' key and a 'price' key. Optionally
    an 'id' key can be used to uniquely identify a product.
    """

    def __init__(self):
        """
        Initialize an empty cart.
        """
        self.cart = []

    def add_product(self, product):
        """
        Add a product to the cart.

        Parameters
        ----------
        product : dict
            A dictionary representing the product. Must contain at least
            'name' and 'price' keys. An optional 'id' key can be provided.

        Raises
        ------
        ValueError
            If the product does not contain the required keys.
        """
        if not isinstance(product, dict):
            raise ValueError("Product must be a dictionary.")
        if "name" not in product or "price" not in product:
            raise ValueError("Product must have 'name' and 'price' keys.")
        self.cart.append(product)

    def remove_product(self, product):
        """
        Remove a product from the cart.

        Parameters
        ----------
        product : dict | str
            If a dictionary, the product is removed by matching either its
            'id' or 'name'. If a string, it is treated as a product name.

        Returns
        -------
        bool
            True if a product was removed, False otherwise.
        """
        # Handle dictionary input
        if isinstance(product, dict):
            product_id = product.get("id")
            product_name = product.get("name")

            for index, item in enumerate(self.cart):
                if (
                    (product_id is not None and item.get("id") == product_id)
                    or (product_name is not None and item.get("name") == product_name)
                ):
                    del self.cart[index]
                    return True

        # Handle string input as product name
        elif isinstance(product, str):
            for index, item in enumerate(self.cart):
                if item.get("name") == product:
                    del self.cart[index]
                    return True

        return False

    def get_total(self):
        """
        Calculate the total price of all products in the cart.

        Returns
        -------
        float
            Sum of the 'price' values of all products.
        """
        return sum(item["price"] for item in self.cart)

    def __repr__(self):
        """
        Return a string representation of the cart for debugging purposes.
        """
        return f"ShoppingCart(cart={self.cart})"