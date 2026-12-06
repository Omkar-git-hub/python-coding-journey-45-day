import random

def generate_random_number(min_value: int = 1, max_value: int = 100) -> int:
    """
    Generate a random integer between min_value and max_value inclusive.

    Parameters
    ----------
    min_value : int, optional
        The lower bound of the random number range. Defaults to 1.
    max_value : int, optional
        The upper bound of the random number range. Defaults to 100.

    Returns
    -------
    int
        A random integer within the specified range.
    """
    return random.randint(min_value, max_value)

if __name__ == "__main__":
    # Example usage: print a random number between 1 and 100
    print(f"Random number between 1 and 100: {generate_random_number()}")