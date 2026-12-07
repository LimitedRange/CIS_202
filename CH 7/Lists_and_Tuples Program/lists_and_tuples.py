# This program reads the contents of CH7numbers.txt file and outputs various statistics requested from the professor. 

def main():
    # Create an empty list
    numbers = []

    # Open the file
    infile = open('CH7numbers.txt', 'r')

    # Read the numbers into the list
    for line in infile:
        number = int(line.strip())
        numbers.append(number)

    # Close the file
    infile.close()

    # Calculate the statistics
    total = sum(numbers)
    count = len(numbers) 
    average = total / count
    largest = max(numbers)
    smallest = min(numbers)

    # Sort the numbers in ascending order
    numbers.sort()

    # Display the results
    print('Sum:', total)
    print(f'Average: {average:.1f}')
    print('Number of numbers:', count)
    print('Largest number:', largest)
    print('Smallest number:', smallest)
    print('Sorted numbers:', numbers)

# Call the main function
main()