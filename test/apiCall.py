from google import genai

client = genai.Client(api_key="ApiKey")  # Replace with your actual API key

r = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="What is the capital of France?"
)

print(r.text)