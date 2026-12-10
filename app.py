import os
import mysql.connector
import pandas as pd
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="Prem Jewellery Feedback", layout="wide")
st.title("Prem Jewellery Feedback Dashboard")

# database se data lo
conn = mysql.connector.connect(
    host="localhost", user="root",
    password=os.getenv("DB_PASSWORD"), database="feedback_db"
)
cursor = conn.cursor()
cursor.execute(
    "SELECT review_text, sentiment, topic, ai_summary FROM reviews WHERE sentiment IS NOT NULL"
)
df = pd.DataFrame(cursor.fetchall(), columns=["Review", "Sentiment", "Topic", "Summary"])
conn.close()

if df.empty:
    st.warning("Abhi koi analysed review nahi hai.")
    st.stop()

# sidebar filters
st.sidebar.header("Filters")
sentiments = st.sidebar.multiselect(
    "Sentiment", sorted(df["Sentiment"].unique()), default=sorted(df["Sentiment"].unique())
)
topics = st.sidebar.multiselect(
    "Topic", sorted(df["Topic"].unique()), default=sorted(df["Topic"].unique())
)
shown = df[df["Sentiment"].isin(sentiments) & df["Topic"].isin(topics)]

# summary numbers
complaints = shown[shown["Sentiment"].isin(["negative", "mixed"])]
top_issue = complaints["Topic"].value_counts().idxmax() if not complaints.empty else "None"

c1, c2, c3 = st.columns(3)
c1.metric("Total reviews", len(shown))
c2.metric("Positive", f"{round((shown['Sentiment'] == 'positive').mean() * 100)}%" if len(shown) else "0%")
c3.metric("Biggest issue", top_issue)

# charts
left, right = st.columns(2)
left.subheader("Sentiment")
left.bar_chart(shown["Sentiment"].value_counts())
right.subheader("Topics")
right.bar_chart(shown["Topic"].value_counts())

# table
st.subheader("Reviews")
st.dataframe(shown, use_container_width=True)