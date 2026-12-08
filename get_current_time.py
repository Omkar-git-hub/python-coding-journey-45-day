from datetime import datetime


def get_current_time() -> str:
    """
    Return the current local time as a string formatted as HH:MM:SS.

    Returns:
        str: Current time in 24-hour format.
    """
    return datetime.now().strftime("%H:%M:%S")


if __name__ == "__main__":
    # When run directly, print the current time.
    print(get_current_time())