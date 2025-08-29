def modify_text(text):
    """
    A simple function to modify text.
    """
    return text.upper()

def main():
    # Ask the user for the input filename
    filename = input("Enter filename:")

    try:
        # Open and read the file
        with open(filename, "r") as infile:
            content = infile.read()

        # Modify the content
        modified_content = modify_text(content)

        # Write to a new file
        new_filename = "modified_" + filename
        with open(new_filename, "w") as outfile:
            outfile.write(modified_content)

        print(f"Success! File has been saved as '{new_filename}'.")

    except FileNotFoundError:
        print("Error: The file does not exist. Please check the name and try again.")
    except PermissionError:
        print("Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f"Something went wrong: {e}")

if __name__ == "__main__":
    main()
