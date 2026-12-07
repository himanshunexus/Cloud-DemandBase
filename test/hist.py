from google import genai

client = genai.Client(api_key="ApiKey")  # Replace with your actual API key

# 1. Initialize the chat session
chat = client.chats.create(model="gemini-3.5-flash-lite")

# 2. First turn
r1 = chat.send_message("Hi! My name is Mahi and I am building a Python app.")
print("Model:", r1.text)

# 3. Second turn (automatically remembers Turn 1)
r2 = chat.send_message("What is my name and what am I building?")
print("Model:", r2.text)