def find_longest_name(names):
    """
    Find the longest name in a list of names.
    
    Args:
        names (list): A list of strings representing names.
        
    Returns:
        str: The longest name in the list, or an empty string if the list is empty.
    """
    if not names:
        return ""
    
    longest = names[0]
    for name in names[1:]:
        if len(name) > len(longest):
            longest = name
    
    return longest

if __name__ == "__main__":
    # Example usage
    names = ["Alice", "Bob", "Christopher", "Diana", "Ethan"]
    longest_name = find_longest_name(names)
    print(f"The longest name is: {longest_name}")