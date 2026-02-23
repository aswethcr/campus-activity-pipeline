import csv
from src.utils.db_connection import get_connection

conn = get_connection()
cursor = conn.cursor()

with open("data/raw/lms_logs.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        cursor.execute(
            "INSERT INTO lms_logs VALUES (%s,%s,%s,%s)",
            (
                row["student_id"],
                row["login_time"],
                row["logout_time"],
                row["course"]
            )
        )

conn.commit()
cursor.close()
conn.close()

print("LMS data ingested")