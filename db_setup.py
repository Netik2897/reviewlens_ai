import mysql.connector
import os
import pandas as pd
from dotenv import load_dotenv
load_dotenv()
# connect to the data base
conn = mysql.connector.connect(
    host ="localhost",
    user ="root",
    password=os.getenv("DB_PASSWORD"),
    database="feedback_db"
    
)

cursor = conn.cursor()
#read csv file 
data = pd.read_csv("reviews.csv")
print("CSV mein rows:", len(data))
print(data.head())
#save each review in data base
for i in range (len(data)):
    name = data["customer_name"][i]
    text =data["review_text"][i]
    date = data["review_date"][i]
    cursor.execute(
        "Insert into reviews(customer_name,review_text,review_date) values(%s,%s,%s)",(name,text,date)
        )
#save changes and closer
conn.commit()
conn.close()
print("Done! reviews saved")    