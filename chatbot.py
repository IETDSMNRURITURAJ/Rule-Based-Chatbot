import re

def get_response(user_input):
    # Normalize input to lowercase
    user_input = user_input.lower()

    # Define rules: {Pattern: Response}
    rules = {
        r'.(hello|hi|hey).': "Hello! How can I help you today?",
        r'.name.': "I'm PyBot, your friendly rule-based assistant.",
        r'.how are you.': "I'm functioning within normal parameters. How about you?",
        r'.(weather|temperature).': "I can't check the live weather yet, but it's always sunny in my code!",
        r'.(bye|goodbye|exit).': "Goodbye! Have a great day.",
        r'.help.': "I can answer questions about my name, my status, or just say hello!"
    }

    # Check for a match in the rules
    for pattern, response in rules.items():
        if re.match(pattern, user_input):
            return response

    return "I'm sorry, I don't understand that. Could you try rephrasing?"

# Main Chat Loop
print("PyBot: Hello! (Type 'exit' to quit)")
while True:
    user_msg = input("You: ")
    if user_msg.lower() in ['exit', 'quit', 'bye']:
        print("PyBot: Goodbye!")
        break

    print("PyBot: " + get_response(user_msg))