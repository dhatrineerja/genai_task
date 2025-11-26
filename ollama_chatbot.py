import requests

def chat(prompt):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": "llama3.1", "prompt": prompt, "stream": False}
    )
    data = response.json()
    return data["response"]

# main loop
while True:
    user_input = input("You: ")
    reply = chat(user_input)
    print("Bot:", reply)


def ollama_chat(message, history):
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": "llama3.1", "prompt": message, "stream": False}
    )
    return response.json()["response"]

