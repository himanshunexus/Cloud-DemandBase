from PIL import Image
from google import genai
img = Image.open("SuperMarioPipe.png")
client = genai.Client(api_key="ApiKey")  # Replace with your actual API key

r = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=["what is shown in this image?", img]
)

print(r.text)