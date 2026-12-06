import random


def select_random_element(lst):
    """
    Selects and returns a random element from the given list.

    Args:
        lst (list): The list from which to select a random element.

    Returns:
        The randomly selected element.

    Raises:
        ValueError: If the list is empty.
    """
    if not lst:
        raise ValueError("Cannot select a random element from an empty list")
    return random.choice(lst)


if __name__ == "__main__":
    sample_list = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
    print(f"Original list: {sample_list}")
    
    random_element = select_random_element(sample_list)
    print(f"Randomly selected element: {random_element}")