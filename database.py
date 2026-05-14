import sqlite3
import pandas as pd

conn = sqlite3.connect("books.db")

df = pd.read_csv("cleaned_books.csv")

df.to_sql("books", conn, if_exists="replace", index=False)

conn.close()

print("✅ Database created")
