import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(api_key=os.getenv("API_KEY"))

MODEL = "gemini-3.5-flash"

review = "we bought a gold necklace, it is fantastic in designing and the resale value was around 92% which was great, but due to our exclusive and fancy design the making charges were much higher, which might be expensive for us"

prompt = f"""You are analysing a customer review for a jewellery shop.

Review: "{review}"

Reply with a JSON object in exactly this format:
{{"sentiment": "...", "topic": "...", "summary": "..."}}

Rules:
- sentiment must be one of: positive, negative, neutral, mixed
- topic must be one of: price, making_charges, quality, design, service, delivery, exchange
- summary must be one short line, maximum 12 words"""

response = client.models.generate_content(
    model=MODEL,
    contents=prompt,
    config=types.GenerateContentConfig(response_mime_type="application/json"),
)

result = json.loads(response.text)

print("Sentiment:", result["sentiment"])
print("Topic:", result["topic"])
print("Summary:", result["summary"])