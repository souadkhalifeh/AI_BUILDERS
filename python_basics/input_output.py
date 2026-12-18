# 1. Printing text and variables
print("hello")

name = "Souad"
age = 25

# print("Name is:", name, "and her age is", age)

# An f-string lets you put variables inside braces.
# print(f"Name is {name} and her age is {age}")

# 2. Reading user input
# input() returns a string.
# name = input("enter your name")
# print(f"Hello {name}")
# print(type(name))

# Use int() to convert the age to a whole number.
# age = int(input("what is your age"))
# print(f"He /she is {age} old")
# print(type(age))

# 3. Calculating the total price
# Use float() for a price with decimals and int() for a whole quantity.
price = float(input("enter the price of your product: "))
quantity = int(input("enter the quantity "))

total = price * quantity
# .2f displays the total with two decimal places.
print(f"Total is: {total:.2f}")
