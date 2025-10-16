import random

# Predefined questions and answers
qa = {
    "hi": "Hello! How can I help you?",
    "hello": "Hi there! What do you want to know?",
    "how are you": "I'm good, thanks for asking!",
    "what is ai": "AI stands for Artificial Intelligence.",
    "bye": "Goodbye! Have a nice day!"
}

def chatbot():
    print("AI Chatbot Ready! (Type 'exit' to quit)")
    while True:
        user_input = input("You: ").lower()
        if user_input == "exit":
            print("Chatbot: Bye!")
            break
        response = qa.get(user_input, "Sorry, I don't understand.")
        print("Chatbot:", response)

chatbot()