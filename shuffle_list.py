def shuffle_list(lst):
    """
    Returns a new list containing all elements of the input list in random order.

    Parameters
    ----------
    lst : list
        The list whose elements are to be shuffled.

    Returns
    -------
    list
        A new list with the elements of ``lst`` shuffled randomly.

    Notes
    -----
    The original list is not modified. The shuffling is performed using
    :func:`random.shuffle`, which shuffles the list in place, so a copy of
    the input list is created before shuffling.
    """
    import random
    shuffled = lst[:]  # create a shallow copy to avoid mutating the original
    random.shuffle(shuffled)
    return shuffled

if __name__ == "__main__":
    # Simple demonstration
    sample = [1, 2, 3, 4, 5]
    print("Original list:", sample)
    print("Shuffled list:", shuffle_list(sample))
    print("Original list after shuffle call (unchanged):", sample)