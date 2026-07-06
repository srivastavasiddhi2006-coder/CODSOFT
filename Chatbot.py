import time

def chatbot_response(user_input):
    # Convert input to lowercase and remove extra spaces
    text = user_input.lower().strip()
    
    # Matching rules and responses
    if 'hello' in text or 'hi' in text or 'hey' in text:
        return "Hello! How can I help you today?"
        
    elif 'how are you' in text:
        return "I'm doing well, thank you for asking! What about you?"
        
    elif 'your name' in text:
        return "I am a simple rule-based AI assistant."
        
    elif 'help' in text:
        return "Sure! I can answer basic questions. Try asking about my name or saying hello."
        
    elif 'bye' in text or 'exit' in text:
        return "Goodbye! Have a great day ahead."
        
    else:
        return "I'm sorry, I didn't quite catch that. Could you please rephrase?"

def main():
    print("Chatbot: Hello! Type 'bye' or 'exit' to stop the chat.")
    
    while True:
        user_input = input("You: ")
        if user_input.lower().strip() in ['bye', 'exit']:
            print("Chatbot: Goodbye!")
            break
            
        # Optional short pause to make it feel more natural
        time.sleep(0.5)
        
        response = chatbot_response(user_input)
        print(f"Chatbot: {response}")

if __name__ == "__main__":
    main()