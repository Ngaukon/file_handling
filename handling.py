# Simple Python program to read from a file and write a modified version to another file

# Ask user for input
file_name = input("Enter the name of the file: ")

try:
    # Open input file
    with open(file_name, "r") as infile:
        content = infile.read()

    # Modify the content (here we convert it to uppercase)
    modified_content = content.upper()

    # Open the output file in write mode and save the modified content
    with open("output.txt", "w") as outfile:
        outfile.write(modified_content)

    print("Modified content saved to output.txt")

except FileNotFoundError:
    print(f"Error: The file '{file_name}' was not found.")



