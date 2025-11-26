from groq import Groq
import os

def chat():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("Error: GROQ_API_KEY environment variable not set.")
        return

    client = Groq(api_key=api_key)
    model = "llama-3.1-8b-instant"  # small and functional

    print(f"Using model: {model}\n")
    print("Chatbot is ready! Type 'exit' to quit.\n")

    messages = []

    while True:
        user_input = input("You: ")
        if user_input.lower() in ("exit", "quit"):
            print("Chatbot: Goodbye!")
            break

        messages.append({"role": "user", "content": user_input})

        try:
            response = client.chat.completions.create(
                model=model,
                messages=messages
            )
            bot_reply = response.choices[0].message.content  # fixed access
        except Exception as e:
            print("Error calling Groq API:", e)
            break

        print("Bot:", bot_reply)
        messages.append({"role": "assistant", "content": bot_reply})


if __name__ == "__main__":
    chat()





