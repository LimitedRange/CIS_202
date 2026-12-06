# Name: LimitedRange
# Description: This program calculates the charge for campus print orders
# based on the number of pages in each order.

# Function to calculate the charge for one print order.
def calculate_charge(page_count):
    # Determine the price per page based on the size of order.
    if page_count <=20:
        rate = 0.10
    elif page_count <= 50:
        rate = 0.08
    else:
        rate = 0.06

    charge = page_count * rate
    return charge

# Display the program title.
print("Welcome to the Campus Print Shop!")

# Ask the customer for the number of orders.
number_of_orders = int(input("How many orders (1-5)? "))

# Validate there is no order less than 1 or greater than 5, otherwise promt the customer again.
while number_of_orders < 1 or number_of_orders > 5:
    print("Error: Enter a number between 1 and 5.")
    number_of_orders = int(input("How many orders (1-5)? "))

# Process each printer order using a loop.
for order_number in range(1, number_of_orders + 1):
    print()
    print("Order", order_number)

    # Ask for pages and validate that the number is at least 1.
    total_pages = int(input("Number of pages (at least 1): "))

    while total_pages < 1:
        print("Error: Pages must be at least 1.")
        total_pages = int(input("Number of pages (at least 1): "))

    # Call the function to calculate the order charge.
    order_charge = calculate_charge(total_pages)

    # Display the charge formatted as currency.
    print(f"Order charges: ${order_charge:.2f}")