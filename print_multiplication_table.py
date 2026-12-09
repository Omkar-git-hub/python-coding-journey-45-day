def print_multiplication_table(n, limit=10):
    """
    Print the multiplication table for a given number.

    Args:
        n (int): The number for which to print the multiplication table.
        limit (int): The upper limit of the multiplication table (default is 10).
    """
    for i in range(1, limit + 1):
        print(f"{n} x {i} = {n * i}")

if __name__ == "__main__":
    number = int(input("Enter a number: "))
    print(f"\nMultiplication Table for {number}:")
    print_multiplication_table(number)