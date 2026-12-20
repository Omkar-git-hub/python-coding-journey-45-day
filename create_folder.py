import os

def create_folder(folder_name):
    """
    Creates a new folder with the specified name.
    
    Args:
        folder_name (str): The name of the folder to create.
        
    Returns:
        bool: True if the folder was created successfully, False otherwise.
    """
    try:
        os.mkdir(folder_name)
        print(f"Folder '{folder_name}' created successfully.")
        return True
    except FileExistsError:
        print(f"Folder '{folder_name}' already exists.")
        return False
    except OSError as e:
        print(f"Error creating folder '{folder_name}': {e}")
        return False

if __name__ == "__main__":
    folder_name = input("Enter the name of the folder to create: ")
    create_folder(folder_name)