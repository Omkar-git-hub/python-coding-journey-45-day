"""
Utility to generate a random One-Time Password (OTP).

The OTP consists of numeric digits only, which is the most common
requirement for verification codes sent via SMS or email.

Functions
---------
generate_otp(length: int = 6) -> str
    Returns a randomly generated OTP string of the specified length.
"""

import secrets
import string
from typing import Final

_DIGITS: Final[str] = string.digits


def generate_otp(length: int = 6) -> str:
    """
    Generate a random numeric OTP.

    Parameters
    ----------
    length : int, optional
        Desired length of the OTP. Must be a positive integer.
        Default is 6.

    Returns
    -------
    str
        A string containing `length` random digits.

    Raises
    ------
    ValueError
        If `length` is not a positive integer.
    """
    if not isinstance(length, int) or length <= 0:
        raise ValueError("OTP length must be a positive integer")

    # Use `secrets.choice` for cryptographically strong randomness.
    return "".join(secrets.choice(_DIGITS) for _ in range(length))