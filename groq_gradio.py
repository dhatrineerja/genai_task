import os
from groq import Groq
import gradio as gr

# Initialize Groq client
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY not set in environment variables")

client = Groq(api_key=api_key)
model = "llama-3.1-8b-instant"

# Store chat history as a list of tuples (user, bot)
conversation_history = []

def groq_chat(user_input):
    global conversation_history
    # Append user input
    conversation_history.append(("You", user_input))
    
    # Prepare messages in Groq format
    messages = [{"role": "user", "content": msg} if role=="You" else {"role":"assistant","content":msg} 
                for role, msg in conversation_history]
    
    # Get bot response
    try:
        response = client.chat.completions.create(
            model=model,
            messages=messages
        )
        bot_reply = response.choices[0].message.content
    except Exception as e:
        bot_reply = f"Error: {e}"
    
    # Append bot reply to history
    conversation_history.append(("Bot", bot_reply))
    
    # Return formatted conversation
    formatted_convo = ""
    for role, msg in conversation_history:
        formatted_convo += f"{role}: {msg}\n"
    
    return formatted_convo

def clear_history():
    global conversation_history
    conversation_history = []
    return "Chat history cleared."

# Create Gradio interface
with gr.Blocks() as demo:
    gr.Markdown("# Groq Chatbot\nChat with llama-3.1-8b-instant")
    chatbox = gr.Textbox(label="Enter your message")
    output_area = gr.Textbox(label="Conversation", lines=20)
    submit_btn = gr.Button("Send")
    clear_btn = gr.Button("Clear Chat")
    
    submit_btn.click(fn=groq_chat, inputs=chatbox, outputs=output_area)
    clear_btn.click(fn=clear_history, inputs=None, outputs=output_area)

# Launch the interface
demo.launch()
