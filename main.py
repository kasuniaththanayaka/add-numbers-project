from inputs import get_numbers
from calculator import add_numbers

while True:
    num1, num2 = get_numbers()      # Get input from the user
    add_numbers(num1, num2)         # Calculate and show the result

    choice = input("Do you want to add more numbers? (yes/no): ").lower()
    if choice != "yes":
        print("Goodbye!")
        break
