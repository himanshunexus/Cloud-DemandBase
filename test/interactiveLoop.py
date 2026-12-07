from google import genai

client = genai.Client(api_key="ApiKey")  # Replace with your actual API key
chat = client.chats.create(model="gemini-3.5-flash-lite")

print("Chat started (type 'exit' to quit)\n")

while True:
    user_input = input("You: ")
    if user_input.strip().lower() == "exit":
        break

    response = chat.send_message(user_input)
    print(f"Gemini: {response.text}\n")