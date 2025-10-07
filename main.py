import ollama


def chat_with_qwen():
    # Simple chat bot with qwen
    """this is a multi-line comment."""
    
    # Check if Ollama service is running and model is available
    try:
        models = ollama.list()
        if not any(model['name'].startswith('qwen2') for model in models['models']):
            print("Error: Qwen2 model not found.")
            print("Please run 'ollama pull qwen2:0.5b' first.")
            return
    except Exception as e:
        print("Error: Cannot connect to Ollama service")
        print("Please ensure:")
        print("1. Ollama is installed (https://ollama.ai/download)")
        print("2. Ollama service is running ('ollama serve')")
        print("3. Your firewall allows the connection")
        print(f"\nError details: {str(e)}")
        return
    
    print('Qwen 2 Chatbot (type "quit" to exit)')
    print("_" * 50)
    
    conversation_history = []

    while True:
        # capture user input
        user_input = input("\n You:").strip()
        if user_input.lower() in ["quit", "exit"]:
            print("Goodbye user")
            break

        if not user_input:
            print("Please enter a message.")
            continue

        # add the user to message history
        conversation_history.append({"role": "user", "content": user_input})

        try:
            # response from the Qwen model
            response = ollama.chat(
                model="qwen2:0.5b",
                messages=conversation_history,
                max_tokens=512,
                temperature=0.7,
            )
            
            assistant_message = response['message']['content']
            
            #add assistant response to message history
            conversation_history.append({"role": "assistant", "content": assistant_message})

            print(f"\n Qwen: {assistant_message}")
            
        except KeyError as ke:
            print(f"Error: Unexpected response format from model: {ke}")
            print("This might be a version mismatch between the ollama package and service")
        except Exception as e:
            if "timeout" in str(e).lower():
                print("Error: Connection timeout. Please check your internet connection and firewall settings.")
            elif "connection refused" in str(e).lower():
                print("Error: Cannot connect to Ollama service. Make sure 'ollama serve' is running.")
            else:
                print(f"Error: {e}")
            print("\nTip: Press Ctrl+C to exit")
            
if __name__ == "__main__":
    chat_with_qwen()
