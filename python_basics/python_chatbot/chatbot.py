# 1. Store the keywords and their replies
responses = {
    "hello": "Hello! How can I help you?",
    "hi": "Hi! Welcome to AI Builders.",
    "python": "Python is a popular programming language.",
    "ai": "AI stands for Artificial Intelligence.",
    "course": "Start learning AI with Python fundamentals!",
    "thanks": "You're welcome!",
}


# 2. Clean the message and split it into words
def preprocess_text(text):
    text = text.strip().lower()
    punctuation = [
        "!", "?", ".", ",", ";", ":", "(", ")", "[", "]",
        "{", "}", '"', "'", "-", "_", "/", "\\",
    ]

    # A space keeps words separate in messages like "hello,python".
    for char in punctuation:
        text = text.replace(char, " ")

    return text.split()


# 3. Find a reply
def get_response(words, responses):
    # The first matching keyword in the dictionary wins.
    for keyword in responses:
        if keyword in words:
            return responses[keyword]

    return "I'm sorry, I didn't understand that. Can you please rephrase?"


# 4. Keep the conversation going
def run_chatbot(responses):
    exit_commands = ("exit", "quit", "bye")
    print("Welcome to the AI BUILDERS Chatbot!")
    print("Type exit, bye or quit to end the conversation.")

    while True:
        user_message = input("You: ")
        words = preprocess_text(user_message)

        # Only end the chat if the whole message is an exit command.
        if " ".join(words) in exit_commands:
            print("Chatbot: Have a great day")
            break

        response = get_response(words, responses)
        print("Chatbot:", response)


# 5. Start the chat only when running this file directly
if __name__ == "__main__":
    run_chatbot(responses)
