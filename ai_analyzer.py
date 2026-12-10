import os
import json
import time
import mysql.connector
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.getenv("API_KEY"))


def analyze(review):
    prompt = f"""Analyse this jewellery shop review: "{review}"
Reply in JSON: {{"sentiment": "positive/negative/neutral/mixed",
"topic": "price/making_charges/quality/design/service/delivery/exchange",
"summary": "max 12 words"}}"""
    res = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(response_mime_type="application/json"),
    )
    return json.loads(res.text)


conn = mysql.connector.connect(
    host="localhost", user="root",
    password=os.getenv("DB_PASSWORD"), database="feedback_db"
)
cursor = conn.cursor()

cursor.execute("SELECT review_id, review_text FROM reviews WHERE sentiment IS NULL")
for review_id, text in cursor.fetchall():
    try:
        r = analyze(text)
        cursor.execute(
            "UPDATE reviews SET sentiment=%s, topic=%s, ai_summary=%s WHERE review_id=%s",
            (r["sentiment"], r["topic"], r["summary"], review_id),
        )
        conn.commit()
        print(review_id, r["sentiment"], r["topic"])
    except Exception as e:
        print("Review", review_id, "fail hua:", e)
    time.sleep(7)
conn.close()