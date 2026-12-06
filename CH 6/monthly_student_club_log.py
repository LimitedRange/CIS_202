# This program creates a file of how many club meetings a student attends
# from a text file of student names and input from the user.

# Open the input file for reading.
input_file = open('members.txt', 'r')

# Open the output file for writing.
output_file = open('member_meetings.txt', 'w')

# Reach each student name from the input file.
for name in input_file:
    name = name.strip()

    # Ask for the number of meetings attended
    meetings = int(input('Enter the number of meetings attended by ' + name + ': '))

    # Write the name and meetings to the new file.
    output_file.write(name + ' ' + str(meetings) + '\n')

# Close both files
input_file.close()
output_file.close()

# Display confirmation to user file was created.
print('The member_meeting.txt file has been created!')