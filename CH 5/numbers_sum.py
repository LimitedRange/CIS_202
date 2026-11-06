# This program calculates the sum of positive numbers.

# Initilize the accumulator.
total = 0

# Get the first number.
number = float(input('Enter a positive number (negative number to quit): '))

# Continue while the number is not negative
while number >= 0:
    total += number

    # Get the next number
    number = float(input('Enter a positive number (negative number to quit): '))

# Display the total.
print(f'The sum of the positive numbers is {total}.')