import subprocess

print("Starting daily campus activity pipeline...")

# Ingestion
subprocess.run(["python3", "-m", "src.ingestion.ingest_rfid"], check=True)
subprocess.run(["python3", "-m", "src.ingestion.ingest_library"], check=True)
subprocess.run(["python3", "-m", "src.ingestion.ingest_lms"], check=True)

print("Ingestion completed.")

# SQL transformations
subprocess.run(
    "mysql -u root -p campus_activity < sql/04_transform_rfid.sql",
    shell=True,
    check=True
)

subprocess.run(
    "mysql -u root -p campus_activity < sql/05_transform_library.sql",
    shell=True,
    check=True
)

subprocess.run(
    "mysql -u root -p campus_activity < sql/06_transform_lms.sql",
    shell=True,
    check=True
)
print("Transformations completed.")
print("Pipeline finished successfully.")
