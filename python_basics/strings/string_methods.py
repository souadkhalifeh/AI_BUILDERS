# 1. Changing letter case
text = "hello python"

print(text.upper())       # HELLO PYTHON
print(text.lower())       # hello python
print(text.capitalize())  # Hello python
print(text.title())       # Hello Python
print(text.swapcase())    # HELLO PYTHON

# 2. Removing spaces from the ends
text = "   Hello World   "

print(text.strip())   # "Hello World"
print(text.lstrip())  # "Hello World   "
print(text.rstrip())  # "   Hello World"

# 3. Replacing text
# replace() returns a new string. Assign it back to save the change.
print(text.replace("World", "Souad"))
text = text.replace("World", "Souad")

phone = "70-234-567"
print(phone.replace("-", "/"))  # 70/234/567

# 4. Finding the first match
# If there is no match, find() returns -1 and index() raises ValueError.
print(text.find("World"))   # -1
print(text.find("Souad"))   # 9 (the three leading spaces count)
print(text.index("Souad"))  # 9

# 5. Counting occurrences
fruit = "banana"
print(fruit.count("a"))  # 3
print(fruit.count("n"))  # 2

# 6. Splitting and joining words
sentence = "Python Machine Learning"
print(sentence.split())  # ['Python', 'Machine', 'Learning']

words = ["I", "Love", "AI"]
print("-".join(words))  # I-Love-AI

# 7. Checking string contents
value = "Hello"
print(value.isalpha())         # True
print(value.isdigit())         # False
print(value.endswith(".pdf"))  # False

nb = "hello123"
print(nb.isalnum())  # True

sent = "Artificial Intelligence"
print("Intelligence" not in sent)  # False because the word is present.

# 8. Printing a backslash
# Two backslashes in the code print as one.
print("Hello\\World")

# 9. Changing the first character
# Strings are immutable, so you cannot change a character in place.
# nb[0] = "H"  # TypeError

# Build a new string using H and everything after the first character.
nb = "H" + nb[1:]
print(nb)  # Hello123
