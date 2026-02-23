import csv
from src.utils.db_connection import get_connection

conn = get_connection()
cursor = conn.cursor()

with open("data/raw/library_logs.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        cursor.execute(
            "INSERT INTO library_logs VALUES (%s,%s,%s,%s)",
            (
                row["student_id"],
                row["checkin_time"],
                row["checkout_time"],
                row["books_issued"]
            )
        )

conn.commit()
cursor.close()
conn.close()

print("Library data ingested")