import datetime
from typing import Optional

def format_current_datetime(format_str: str = "%Y-%m-%d %H:%M:%S") -> str:
    """
    Returns the current date and time formatted according to the given format string.

    Args:
        format_str (str): A datetime format string compatible with strftime.
                          Defaults to "%Y-%m-%d %H:%M:%S".

    Returns:
        str: The formatted current date and time.
    """
    return datetime.datetime.now().strftime(format_str)

if __name__ == "__main__":
    # Example usage
    print(format_current_datetime())
    # Custom format example
    print(format_current_datetime("%A, %d %B %Y %I:%M:%S %p"))