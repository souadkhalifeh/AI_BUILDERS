# 1. Assigning multiple values
# Each variable gets the value in the same position.
name, age, salary = "souad", 25, 5000

# Changing the order changes what each variable gets.
# name, age, salary = 25, 52000, "souad"

print(name)
print(age)
print(salary)

# 2. Assigning the same value to multiple variables
x = y = z = 20

# print(x)
# print(y)
# print(z)

# 3. Swapping two values
a = 10
b = 20

a, b = b, a
print(a)
print(b)

# 4. Constants
# Use uppercase names for values you intend to keep the same.
DAYS_IN_WEEK = 7
MONTHS_IN_YEAR = 12

days_in_week = DAYS_IN_WEEK
print(days_in_week)
