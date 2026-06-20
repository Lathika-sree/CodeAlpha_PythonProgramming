
def chatbot():
    print("🤖 Welcome to the Basic Chatbot!")
    print("Type 'bye' to end the chat.\n")

    while True:
        user = input("You: ").lower()

        if user == "hello":
            print("Bot: Hi! Nice to meet you.")
        elif user == "how are you":
            print("Bot: I'm fine, thank you!")
        elif user == "what is your name":
            print("Bot: My name is CodeAlpha Chatbot.")
        elif user == "who created you":
            print("Bot: I was created using Python.")
        elif user == "thank you":
            print("Bot: You're welcome!")
        elif user == "bye":
            print("Bot: Goodbye! Have a nice day.")
            break
        else:
            print("Bot: Sorry, I don't understand that.")
chatbot()