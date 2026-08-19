from ollama import chat
question="what is artificial intelligence?"
response = chat(
    model="gemma3:1b",
    messages=[
        {
            "role": "user",
            "content": question
        }
    ]
)

print(response.message.content)