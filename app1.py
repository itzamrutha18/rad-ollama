from ollama import chat

while True:
    question = input("You: ")

    if question.lower() == "exit":
        print("Chatbot: Bye! 👋")
        break

    response = chat(
        model="gemma3:1b",
        messages=[
            {
                "role": "user",
                "content": question
            }
        ]
    )

    print("Chatbot:", response.message.content)