def countdown(start):
    """
    Return a list counting down from `start` to 0 inclusive.

    Parameters
    ----------
    start : int
        The number to start counting down from. Must be a non‑negative integer.

    Returns
    -------
    list[int]
        A list of integers in descending order from `start` to 0.

    Raises
    ------
    ValueError
        If `start` is not an integer or is negative.
    """
    if not isinstance(start, int):
        raise ValueError("Start must be an integer")
    if start < 0:
        raise ValueError("Start must be non‑negative")
    return list(range(start, -1, -1))


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        try:
            n = int(sys.argv[1])
            for number in countdown(n):
                print(number)
        except ValueError as e:
            print(e)