import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password = os.getenv("DB_PASSWORD"),
    database="inventory_db"
)

cursor = conn.cursor()

print("Database Connected Successfully!")