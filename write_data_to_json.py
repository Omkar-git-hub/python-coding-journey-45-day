import json

def write_data_to_json(filename, data):
    """
    Writes data to a JSON file.
    
    Args:
        filename (str): The name of the file to write to.
        data (dict or list): The data to write to the file.
    """
    with open(filename, 'w') as file:
        json.dump(data, file, indent=4)

if __name__ == "__main__":
    # Example data to write
    sample_data = {
        "name": "John Doe",
        "age": 30,
        "city": "New York",
        "hobbies": ["reading", "coding", "gaming"]
    }
    
    filename = "data.json"
    write_data_to_json(filename, sample_data)
    print(f"Data written to {filename}")