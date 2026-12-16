# 1. Converting a string to an integer
age = "22"
print(age)
print(type(age))

age = int(age)
print(type(age))

# 2. Converting a price before multiplying
price = "50"
quantity = 3

total = int(price) * quantity
print(total)

# 3. Implicit and explicit conversion
# Implicit conversion happens automatically when adding an int and a float.
# number = 5 + 5.5
# print(number)
# print(type(number))

# Explicit conversion uses a function such as float(), int() or str().
# number = float(5)
# print(type(number))

# x = "10"
# y = 5

# result = int(x) + y
# print(result)

# value = str(10)
# print(type(value))

# 4. Converting floats and booleans to integers
# int() drops the fractional part. Use a number from section 3.
# print(int(number))
# print(int(9.9))
# print(int(-5.9))

# True becomes 1 and False becomes 0.
# print(int(True))
# print(int(False))

# 5. Converting numbers and strings to booleans
# Zero is False. Any nonzero number is True.
# print(bool(0))
# print(bool(1))
# print(bool(10))
# print(bool(0.05))

# An empty string is False. A nonempty string is True.
# print(bool(""))
# print(bool("hello"))

# 6. Keeping the original string
number = "25"
converted_number = int(number)
print(type(number))
print(type(converted_number))

# 7. Strings that int() cannot convert directly
# "Hello" is not a number, so int() raises a ValueError.
# sentence = int("Hello")
# print(sentence)
# print(type(sentence))

# "10.5" contains a decimal point, so int() also raises a ValueError.
# decimal = int("10.5")
# print(decimal)
# print(type(decimal))

# 8. Converting a decimal string to an integer
# Convert to a float first, then to an integer.
# decimal = "10.5"
# decimal = float(decimal)
# decimal = int(decimal)
# print(decimal)
# print(type(decimal))

# The same conversion in one line
decimal = int(float("10.5"))
print(decimal)
print(type(decimal))
