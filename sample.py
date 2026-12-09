from dotenv import load_dotenv
from groq import Groq
load_dotenv()  # reads the .env file in this folder
client=Groq()

resp = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {"role": "system","content": "you are a patient python tutor, answer in 3 lines."},
        {"role": "user","content":"what is a list comprehension?"}
    ],
    temperature = 0.7,
    top_p = 0.4,
    max_tokens=200,
)
print(resp.choices[0]. message.content)