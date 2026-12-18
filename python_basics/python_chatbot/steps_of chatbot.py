# Run this file for the one-message chatbot in Step 6.
# For Steps 4 and 5, keep Step 3 active and comment out Step 6.

# 1. Plan the chatbot
# Input: Read the user's message.
# Processing: Clean the message, look for keywords and choose a reply.
# Output: Show the reply.

# 2. Read and repeat a message
print("Welcome to the AI BUILDERS Chatbot!")

# user_message = input("You: ")
# print("You said:", user_message)

# 3. Clean the message
# strip() removes spaces at the ends. lower() changes "HELLO" to "hello".
# user_message = input("You: ")
# user_message = user_message.strip()
# user_message = user_message.lower()

# The same steps in one line
user_message = input("You: ").strip().lower()
print(user_message)

# 4. Match the whole message
# Try "hello", then "Hello, how are you?". Only the first matches "hello".
# if user_message == "hello":
#     print("Chatbot: Hello! How can I assist you today?")
# elif user_message == "how are you?":
#     print("Chatbot: I'm doing great, what about you?")
# elif user_message == "bye":
#     print("Chatbot: Goodbye! Have a great day!")
# else:
#     print("Chatbot: I'm sorry, I didn't understand that. Can you please rephrase?")

# 5. Look for keywords inside a message
# Now "I want to learn Python" matches "python".
# if "hello" in user_message:
#     print("Chatbot: Hello! How can I assist you today?")
# elif "how are you" in user_message:
#     print("Chatbot: I'm doing great, what about you?")
# elif "python" in user_message:
#     print("Chatbot: Python is a programming language.")
# elif "ai" in user_message:
#     print("Chatbot: AI is a trendy field in computer science.")
# elif user_message == "bye":
#     print("Chatbot: Goodbye! Have a great day!")
# else:
#     print("Chatbot: I'm sorry, I didn't understand that. Can you please rephrase?")

# Searching a string also finds "ai" inside "waiting".
# message = "I am waiting"
# print("ai" in message)  # True

# Split the message to check whole words.
# words = message.lower().split()
# print(words)          # ['i', 'am', 'waiting']
# print("ai" in words)  # False

# A question mark still sticks to the word.
# sent = "what is AI?"
# words = sent.lower().split()
# print(words)          # ['what', 'is', 'ai?']
# print("ai" in words)  # False

# Replace punctuation with spaces before splitting.
# sent = sent.replace("?", " ")
# sent = sent.replace("!", " ")
# sent = sent.replace(".", " ")
# sent = sent.replace(",", " ")
# words = sent.lower().split()
# print(words)          # ['what', 'is', 'ai']
# print("ai" in words)  # True

# 6. Store replies in a dictionary
# Each key is a keyword. Its value is the reply.
responses = {
    "hello": "Hello! How can I help you?",
    "hi": "Hi! Welcome to AI Builders.",
    "python": "Python is a popular programming language.",
    "ai": "AI stands for Artificial Intelligence.",
    "course": "Start learning AI with Python fundamentals!",
    "thanks": "You're welcome!",
    "bye": "Goodbye! Have a great day!",
}

default_response = "I'm sorry, I didn't understand that. Can you please rephrase?"

# Apply the punctuation fix from Step 5 before looking up a reply.
for char in "?!.,":
    user_message = user_message.replace(char, " ")
words = user_message.split()

# Without the else block, an unknown message would get no reply.
for keyword in responses:
    if keyword in words:
        print("Chatbot:", responses[keyword])
        break
else:
    # This runs when the loop finishes without a break.
    print("Chatbot:", default_response)

# 7. Keep the conversation running
# Keep only the welcome message, responses and default_response active.
# Uncomment the loop below. Type "exit" to stop.

# while True:
#     user_message = input("You: ").strip().lower()
#     if user_message == "exit":
#         print("Chatbot: Goodbye!")
#         break
#
#     for char in "?!.,":
#         user_message = user_message.replace(char, " ")
#     words = user_message.split()
#     response = default_response
#     for keyword in responses:
#         if keyword in words:
#             response = responses[keyword]
#             break
#
#     print("Chatbot:", response)

# To accept three exit commands, put this tuple before the while loop:
# exit_commands = ("exit", "quit", "bye")
# Then replace the exit check with this line:
#     if user_message in exit_commands:

# 8. Organize the final chatbot into functions
# Open chatbot.py to see how the three functions work together.
# Try these examples in a Python shell from the python_chatbot folder.

# Clean the message, including punctuation, before matching words.
# from chatbot import preprocess_text
# print(preprocess_text("  Hello, World!  "))  # ['hello', 'world']
# print(preprocess_text("What is AI?"))        # ['what', 'is', 'ai']

# Find the first matching reply or return the default.
# from chatbot import get_response, responses
# words = preprocess_text("What is Python?")
# print(get_response(words, responses))  # Python is a popular programming language.

# Run the conversation. The loop now handles "bye" as an exit command.
# from chatbot import run_chatbot
# run_chatbot(responses)
