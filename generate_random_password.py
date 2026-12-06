import random
import string


def generate_random_password(length: int = 12) -> str:
    """
    Generate a random password.

    The password will contain at least one lowercase letter, one uppercase letter,
    one digit, and one punctuation character. The remaining characters are chosen
    from the full set of ASCII letters, digits, and punctuation.

    Args:
        length: Desired length of the password. Must be at least 4.

    Returns:
        A randomly generated password string.

    Raises:
        ValueError: If ``length`` is less than 4.
    """
    if length < 4:
        raise ValueError("Password length must be at least 4 to include required character types.")

    # Required character types
    password_chars = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(string.digits),
        random.choice(string.punctuation),
    ]

    # Fill the rest of the password
    all_allowed = string.ascii_letters + string.digits + string.punctuation
    password_chars.extend(random.choices(all_allowed, k=length - 4))

    # Shuffle to avoid predictable ordering
    random.shuffle(password_chars)

    return "".join(password_chars)