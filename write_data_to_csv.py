import csv

def write_data_to_csv(filename, data, headers=None):
    """
    Writes data to a CSV file.

    Args:
        filename (str): The name of the CSV file to write to.
        data (list): A list of rows to write. Each row can be a list or tuple.
        headers (list, optional): A list of column headers. Defaults to None.
    """
    with open(filename, mode='w', newline='') as file:
        writer = csv.writer(file)
        
        if headers:
            writer.writerow(headers)
        
        for row in data:
            writer.writerow(row)

if __name__ == "__main__":
    # Example usage
    sample_data = [
        ["Alice", 30, "Engineer"],
        ["Bob", 25, "Designer"],
        ["Charlie", 35, "Manager"]
    ]
    
    headers = ["Name", "Age", "Job"]
    
    write_data_to_csv("sample_output.csv", sample_data, headers)
    print("Data written to sample_output.csv")