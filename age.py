import datetime

def calculate_age(birth_year: int) -> int:
    """
    Calculate the age based on the current year and the provided birth year.

    Parameters:
    birth_year (int): The year of birth.

    Returns:
    int: The calculated age.
    """
    if not isinstance(birth_year, int):
        raise TypeError("birth_year must be an integer")
    current_year = datetime.datetime.now().year
    return current_year - birth_year