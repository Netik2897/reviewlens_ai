CREATE DATABASE IF NOT EXISTS feedback_db;
USE feedback_db;

CREATE TABLE IF NOT EXISTS reviews (
    review_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_name VARCHAR(100),
    review_text TEXT NOT NULL,
    review_date DATE NOT NULL,
    sentiment VARCHAR(50),
    topic VARCHAR(50),
    ai_summary VARCHAR(255)
);
