# 1. Accessing characters by index
# Count from 0 on the left or -1 on the right.
# Character     P   y   t   h   o   n
# Positive      0   1   2   3   4   5
# Negative     -6  -5  -4  -3  -2  -1
text = "Python"

print(text[0])  # P
print(text[1])  # y
print(text[2])  # t
print(text[3])  # h
print(text[4])  # o
print(text[5])  # n

# print(text[6])  # IndexError because the last index is 5.

# 2. Slicing a string
# string[start:stop:step]
# Start at the first index and stop before the stop index.
print(text[0:5:2])  # Pto (indices 0, 2 and 4)
print(text[2:3])    # t
print(text[:3])     # Pyt
print(text[2:])     # thon
print(text[::2])    # Pto

# 3. Counting characters
print(len(text))  # 6

# 4. Joining strings with +
first_name = "souad"
last_name = "khalifeh"
full_name = first_name + " " + last_name
print(full_name)

# 5. Repeating a string with *
print("- " * 10)
