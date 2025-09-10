#Opens and reads a text file named sample.txt. ,
# Prints its content line by line. ,
# #Handles errors gracefully if the file does not exist.

def read_file(filename):
    try:
        with open(filename, "r") as file:
            content = file.read()
            print("File content:\n")
            print(content)
            file.close()
    except FileNotFoundError:
        print(f"Error: The file '{filename}' does not exist.")

# Example usage
read_file("Sample.txt")
