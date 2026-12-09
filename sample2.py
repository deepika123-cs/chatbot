from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq()

# Store conversation history
messages = [
    {
        "role": "system",
        "content": "You are a patient Python tutor. Answer in simple English."
    }
]

print("Welcome to Groq Chatbot!")
print("Type 'exit' to stop the conversation.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Chatbot: Goodbye! Have a nice day.")
        break

    # Add user message to history
    messages.append({
        "role": "user",
        "content": user_input
    })

    # Send complete conversation history
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
        temperature=0.7,
        top_p=0.9,
        max_tokens=200
    )

    # Get assistant response
    bot_reply = response.choices[0].message.content

    print("Chatbot:", bot_reply)

    # Add assistant response to history
    messages.append({
        "role": "assistant",
        "content": bot_reply
    })