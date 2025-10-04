
print("🤖 Hi! I'm ChatBot. Type 'bye' to exit.\n")
while True:
    user_input = input("You: ").lower()  
    if user_input == "hello" or user_input == "hi":
        print("ChatBot: Hello there! How are you?")
    elif "how are you" in user_input:
        print("ChatBot: I'm just a bot, but I'm doing great! What about you?")
    elif "fine" in user_input or "good" in user_input:
        print("ChatBot: Nice to hear that! How can I help you today?")
    elif "name" in user_input:
        print("ChatBot: I'm a simple Python chatbot created by you!")
    elif "time" in user_input:
        from datetime import datetime
        print("ChatBot: The current time is:", datetime.now().strftime("%H:%M:%S"))
    elif "bye" in user_input:
        print("ChatBot: Goodbye! Have a great day! 👋")
        break
    else:
        print("ChatBot: Sorry, I didn’t understand that. Can you say it another way?")
