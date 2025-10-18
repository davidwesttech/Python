import os  # Import the OS module to interact with the file system

def get_file_info(path="."):
    """
    Walk through a directory and collect info about each file:
    - name
    - full path
    - size in bytes

    Args:
        path (str): The folder path to scan. Defaults to current directory.
    Returns:
        list: A list of dictionaries containing file info
    """
    file_info_list = []  # Initialize empty list to store file info

    # os.walk() recursively walks through the folder and all subfolders
    for root, dirs, files in os.walk(path):
        for file in files:
            file_path = os.path.join(root, file)  # Get full file path
            try:
                size = os.path.getsize(file_path)  # Get file size in bytes
            except OSError:
                size = None  # If file can't be accessed, set size to None

            # Create a dictionary with file info and append to the list
            file_info_list.append({
                "name": file,
                "path": file_path,
                "size_bytes": size
            })

    return file_info_list  # Return the list of dictionaries


if __name__ == "__main__":
    # Ask user to enter a directory path
    directory_path = input("Enter directory path (press Enter for current directory): ").strip()
    
    # If user presses Enter, use current working directory
    if directory_path == "":
        directory_path = "."

    # Call the function to get file info
    files = get_file_info(directory_path)

    # Print each file dictionary on its own line
    for f in files:
        print(f)
