# ReviewLens AI

AI-powered customer feedback analyzer for jewellery shops, built with Python, MySQL, Gemini and Streamlit.

## Problem

A shop owner gets many customer reviews but has no time to read each one. This project reads the reviews automatically and shows what customers like, what they complain about, and which topic needs attention first.

## Features

- Loads customer reviews from a CSV file into MySQL
- Uses the Gemini API to classify each review by sentiment (positive, negative, neutral, mixed) and topic (price, making charges, quality, design, service, delivery, exchange)
- Generates a one-line summary for every review
- Streamlit dashboard with sidebar filters, summary numbers and charts
- Secrets (database password, API key) kept in a `.env` file, never in code

## Tech Stack

Python, MySQL, pandas, Gemini API (google-genai), Streamlit

## Screenshots

![Dashboard](screenshots/dashboard.png)
![Filters](screenshots/filters.png)

## How to Run

1. Clone the repository and install the libraries:
   ```
   pip install -r requirements.txt
   ```
2. Create the database: run `schema.sql` in MySQL.
3. Copy `.env.example` to `.env` and add your MySQL password and Gemini API key.
4. Put your reviews in `reviews.csv` (columns: customer_name, review_text, review_date). A sample is in `sample_reviews.csv`.
5. Load the reviews into MySQL:
   ```
   python db_setup.py
   ```
6. Analyse them with AI:
   ```
   python ai_analyzer.py
   ```
7. Start the dashboard:
   ```
   streamlit run app.py
   ```

## How It Works

CSV file -> MySQL -> Gemini API (JSON output) -> MySQL -> Streamlit dashboard

## Limitations

- Tested on sample review data for a jewellery shop.
- The Gemini free tier allows only about 20 requests per day, so large review sets need batching or a paid plan.
- Reviews that mention more than one topic get only one topic label.

## Future Work

- Batch processing (many reviews in one API request)
- CSV upload inside the dashboard
- Trend chart by date
- Accuracy evaluation against manually labelled reviews

## Author

Netik Agrawal | https://www.linkedin.com/in/netik-agrawal/ | https://github.com/Netik2897
