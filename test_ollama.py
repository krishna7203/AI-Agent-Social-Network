
from ollama import chat

response = chat(
    model="qwen2.5:3b",
    messages=[
        {
            "role": "user",
            "content": "You are Swiggy AI. Write a short professional response to a new food delivery discount announcement."
        }
    ]
)

print("LOCAL AI RESPONSE:")
print(response.message.content)
