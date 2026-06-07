def rule_based_chatbot():
    print("Chatbot: Hello! I am a rule-based AI. (Type 'bye' or 'exit' to stop the chat)")
    print("-" * 50)
    
    while True:
        user_input = input("You: ").strip().lower()
        
        # Rule 1: Exit condition
        if user_input == "bye" or user_input == "exit":
            print("Chatbot: Goodbye! Have a great day!")
            break
            
        # Rule 2: Greetings
        elif "hello" in user_input or "hi" in user_input or "hey" in user_input:
            print("Chatbot: Hello there! How can I help you today?")
            
        # Rule 3: Name inquiry
        elif "your name" in user_input or "who are you" in user_input:
            print("Chatbot: I am a simple rule-based chatbot built for completing Task 1.")
            
        # Rule 4: Asking how the bot is doing
        elif "how are you" in user_input:
            print("Chatbot: I'm good and functioning perfectly! what about you?")

        # Rule 5: Asking the bot for any thing new
        elif "what's new" in user_input or "Any thing new" in user_input:
            print("chatbot: There is a bundel of news about today! There is any specific thing that you want to know?")

        # Rule 6: Asking the bot about the news
        elif "today news" in user_input:
            print("chatbot: I do have basic info about news hence, I will refer you to go to google for the news")
            
        # Rule 7: Project specifics (Pattern matching helper)
        elif "task 1" in user_input or "project" in user_input:
            print("Chatbot: This project demonstrates basic natural language processing using conditional logic!")
            
        # Rule 8: Catch-all fallback for unrecognized inputs
        else:
            print("Chatbot: I'm sorry, I don't quite understand that. Could you try asking something else?")
            
        print()  # Adds a blank line for better readability

# Run the chatbot program
rule_based_chatbot()