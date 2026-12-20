import os

def check_file_extension(file_path, extension):
    """
    Check if the given file path has the specified extension.
    
    Args:
        file_path (str): The path to the file.
        extension (str): The extension to check for (e.g., '.txt', 'txt').
        
    Returns:
        bool: True if the file has the specified extension, False otherwise.
    """
    # Normalize the extension to ensure it starts with a dot
    if not extension.startswith('.'):
        extension = '.' + extension
        
    # Get the file extension
    _, ext = os.path.splitext(file_path)
    
    # Compare extensions (case-insensitive)
    return ext.lower() == extension.lower()

if __name__ == "__main__":
    # Example usage
    test_files = [
        ("document.txt", ".txt"),
        ("document.txt", "txt"),
        ("image.png", ".jpg"),
        ("script.py", ".py"),
        ("data.csv", "csv"),
        ("no_extension", ".txt"),
        ("archive.tar.gz", ".gz"),
        ("archive.tar.gz", ".tar"),
    ]
    
    print("File Extension Checker")
    print("-" * 30)
    
    for file_path, ext in test_files:
        result = check_file_extension(file_path, ext)
        status = "✓" if result else "✗"
        print(f"{status} {file_path} has extension {ext}: {result}")