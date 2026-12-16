# 1. Operators and operands
x = 11
y = 5

# In the expression 10 + 5, + is the operator and 10 and 5 are the operands.
result = x + y
print(result)

# 2. Arithmetic operators
print("Addition: ", x + y)
print("Subtraction: ", x - y)
print("Multiplication: ", x * y)
print("Division: ", x / y)
print("Modulus: ", x % y)
print("Exponentiation: ", x ** y)
print("Floor Division: ", x // y)

# 3. Division and floor division
# / gives a float. // rounds the quotient down.
print(10 / 3)
print(10 // 3)

# On the number line, -4 is below -3.33.
# -4 -3 -2 -1 0 1 2 3 4 5 6 7 8 9
print(-10 / 3)
print(-10 // 3)      # -4
print(int(-10 / 3))  # -3 because int() rounds toward zero

# 4. Checking even and odd numbers
# Dividing by 2 leaves a remainder of 0 for even numbers and 1 for odd numbers.
even_nb = 8
odd_nb = 7

remainder = even_nb % 2
odd_remainder = odd_nb % 2

print("Remainder: ", remainder)
print("Odd Remainder: ", odd_remainder)

# 5. Order of operations
# Multiply before adding.
result = 2 + 3 * 4  # 14
print(result)

# Parentheses make the addition happen first.
result = (2 + 3) * 4  # 20
print(result)

# Calculate the power, then multiply, then add.
result = 2 + 3 * 4 ** 2  # 50
print(result)

# Work from left to right when these operators have equal priority.
print(20 / 5 * 2)  # 8.0
print(10 - 3 + 2)  # 9

# Powers group from right to left, so Python calculates 3 ** 2 first.
print(2 ** 3 ** 2)  # 512
