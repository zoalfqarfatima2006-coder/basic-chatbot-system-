def chatbot_response(user_input):
    user_input = user_input.lower()

    if user_input == "hello":
        return "Hi!"
    elif user_input == "how are you":
        return "I am fine"
    elif user_input == "bye":
        return "Goodbye"
    else:
        return "Sorry, I don't understand that"


print("=== Simple Chatbot ===")
print("Type 'bye' to exit\n")

while True:
    user_input = input("You: ")

    reply = chatbot_response(user_input)
    print("Bot:", reply)

    if user_input.lower() == "bye":
        break