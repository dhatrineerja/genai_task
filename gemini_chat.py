from google import genai
import os

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

print("Chatbot ready! Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    response = client.models.generate_content(
        model="models/gemini-2.5-flash",
        contents=user_input
    )

    print("Bot:", response.text)
