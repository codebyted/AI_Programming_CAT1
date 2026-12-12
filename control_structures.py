try:
    num = int(input("Enter a number: "))
except ValueError:
    num = None

if num is None:
    print("Invalid input – please enter a whole number.")
elif num < 0:
    print("Invalid input – negative numbers not allowed.")
elif num % 2 == 0:
    print("Even number")
else:
    print("Odd number")