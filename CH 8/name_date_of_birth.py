# This program formats a users first and last name and date of birth.

def main():
    # Create a list of month names.
    months = ['January', 'February', 'March', 'April',
              'May', 'June', 'July', 'August',
              'September', 'October', 'November', 'December']

    # Get the user's name and date of birth.
    name = input('Enter your first and last name: ')
    dob = input('Enter your date of birth (MM/DD/YYYY): ')

    # Split the first and last name.
    first_name, last_name = name.split()

    # Capitalize the first and last name
    first_name = first_name.capitalize()
    last_name = last_name.capitalize()

    # Count the characters in the name
    count = 0

    for character in name:
        if character.isalpha():
            count +=1

    # Split the date of birth
    month, day, year = dob.split('/')

    # Convert the month number to the month name
    month_name = months[int(month) - 1]

    # Convert the day to an integer
    day = int(day)

    # Display the results for the user
    print(f'{first_name} {last_name}, there are {count} '
          f'characters in your name and your date of birth '
          f'is {month_name} {day}, {year}.')

# Call the main function
main()