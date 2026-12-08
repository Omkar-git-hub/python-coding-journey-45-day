def filter_names_by_length(names, min_length=3, max_length=10):
    """
    Filter a list of names based on their length.
    
    Args:
        names (list): A list of names (strings).
        min_length (int): The minimum length of the names to include.
        max_length (int): The maximum length of the names to include.
    
    Returns:
        list: A list of names that meet the length criteria.
    """
    return [name for name in names if min_length <= len(name) <= max_length]

if __name__ == "__main__":
    # Example usage
    names = ["Alice", "Bob", "Charlie", "David", "Eve", "Frank", "Grace", "Henry"]
    filtered_names = filter_names_by_length(names, min_length=4, max_length=6)
    print("Filtered names:", filtered_names)