# This program opens a file and pulls the unique words from it for the user.

def main():
    # Open the text file
    infile = open('Text2.txt', 'r')

    # Read the contents of the file
    contents = infile.read()

    # Close the file
    infile.close()

    # Split the contents into individual words
    words = contents.split()

    # Create a set of unique words
    unique_words = set(words)

    for word in sorted(unique_words):
        print(word)

# Call the main function
main()